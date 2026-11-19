import importlib
import tkinter as tk
from tkinter import messagebox

import data

WARNA_BIRU_TUA = "#112250"
WARNA_BIRU = "#2563eb"


class LoginForm(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PixelMart - Login")
        self.geometry("520x470")
        self.resizable(True, True)
        self.minsize(420, 440)

        # ===== Header =====
        header = tk.Frame(self, bg=WARNA_BIRU_TUA, height=120)
        header.pack(fill="x", padx=12, pady=(12, 0))
        header.pack_propagate(False)
        tk.Label(header, text="PixelMart", font=("Segoe UI", 28, "bold"),
                 bg=WARNA_BIRU_TUA, fg="white").pack(pady=(22, 0))
        tk.Label(header, text="Kasir Pintar, Bisnis Lebih Mudah",
                 font=("Segoe UI", 10), bg=WARNA_BIRU_TUA, fg="#c7d2fe").pack()

        # ===== Isi form =====
        body = tk.Frame(self)
        body.pack(fill="both", expand=True, padx=30, pady=16)

        tk.Label(body, text="Username", font=("Segoe UI", 11)).pack(anchor="w")
        self.txt_user = tk.Entry(body, font=("Segoe UI", 11))
        self.txt_user.pack(fill="x", pady=(2, 10), ipady=3)

        tk.Label(body, text="Password", font=("Segoe UI", 11)).pack(anchor="w")
        self.txt_pass = tk.Entry(body, font=("Segoe UI", 11), show="*")
        self.txt_pass.pack(fill="x", pady=(2, 4), ipady=3)

        self.var_lihat = tk.BooleanVar(value=False)
        tk.Checkbutton(body, text="Tampilkan kata sandi", variable=self.var_lihat,
                       command=self.toggle_password, font=("Segoe UI", 10)
                       ).pack(anchor="w", pady=(0, 14))

        tombol = tk.Frame(body)
        tombol.pack(anchor="e")
        tk.Button(tombol, text="Login", width=10, bg=WARNA_BIRU, fg="white",
                  command=self.proses_login).pack(side="left", padx=(0, 6))
        tk.Button(tombol, text="Close", width=10, command=self.destroy
                  ).pack(side="left")

        

        self.bind("<Return>", lambda e: self.proses_login())
        self.txt_user.focus()

    def toggle_password(self):
        self.txt_pass.config(show="" if self.var_lihat.get() else "*")

    def proses_login(self):
        username = self.txt_user.get().strip()
        password = self.txt_pass.get()

        if not username or not password:
            messagebox.showwarning("Peringatan", "Username dan Password harus diisi!")
            return

        user, error = data.login(username, password)
        if error:
            messagebox.showerror("Gagal", error)
            self.txt_pass.delete(0, "end")
            self.txt_pass.focus()
            return

        self.buka_dashboard(user)

    def buka_dashboard(self, user):
        """Admin -> dashboard admin. Kasir & Gudang -> dashboard kasir.
        Kalau admin_dashboard.py belum ada, admin sementara memakai dashboard.py lama."""
        if user["peran"] == "Admin":
            kandidat = [("admin_dashboard", "AdminDashboard", True),
                        ("dashboard", "DashboardForm", False)]  # versi lama
        else:
            kandidat = [("kasir_dashboard", "KasirDashboard", True)]

        form, pakai_user = None, True
        for modul, kelas, pakai in kandidat:
            try:
                form = getattr(importlib.import_module(modul), kelas)
                pakai_user = pakai
                break
            except (ImportError, AttributeError):
                continue

        if form is None:
            messagebox.showinfo(
                "Login Berhasil",
                f"Selamat datang, {user['nama']}!nPeran: {user['peran']}\n\n"
                f"(Dashboard belum dibuat: {kandidat[0][0]}.py)",
            )
            data.logout()
            return

        self.txt_pass.delete(0, "end")
        self.withdraw()
        if pakai_user:
            form(self, user)
        else:
            form(self)


if __name__ == "__main__":
    LoginForm().mainloop()