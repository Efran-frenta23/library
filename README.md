# 📚 Sistem Perpustakaan Digital

Aplikasi manajemen perpustakaan berbasis Django dengan Tailwind CSS, mendukung dua role pengguna: **Admin** dan **Pengunjung**.

## ✨ Fitur Utama

### 🔐 Sistem Login Terpisah
- **Admin**: `/login-admin/` → Dashboard Admin
- **Pengunjung**: `/login-pengunjung/` → Dashboard Pengunjung
- Validasi role dengan Django Messages
- Registrasi akun baru untuk pengunjung

### 👨‍💼 Fitur Admin
- **Dashboard** dengan statistik (total buku, buku tersedia, buku dipinjam, total peminjaman)
- **Kelola Tema** (CRUD)
- **Kelola Buku** (CRUD + Upload gambar)
- **Kelola Peminjaman** (View semua peminjaman)
- **Toggle Status Buku** manual
- **Profile Admin** (Edit profile + statistik personal)

### 👥 Fitur Pengunjung
- **Dashboard** dengan buku tersedia
- **Lihat Buku** (Card layout dengan Tailwind)
- **Detail Buku** lengkap
- **Filter** berdasarkan tema
- **Search** judul/penulis buku
- **Pinjam Buku** (dengan validasi)
- **Kembalikan Buku**
- **Profile** (buku yang dipinjam + riwayat + edit profile)

### 🎨 Desain UI
- **Tailwind CSS** (via CDN)
- Warna: 🟢 Primary (Hijau #10b981), 🟡 Secondary (Kuning #fbbf24)
- **Navbar** responsif, **Sidebar** untuk admin, **Card layout** untuk buku
- **Badge status**: Hijau = Tersedia, Merah = Dipinjam

## 🛠 Teknologi

- Django 6.0.2 | uv package manager | Tailwind CSS | SQLite3 | Python 3.12

## 📦 Instalasi & Menjalankan

```bash
# 1. Install dependencies
uv sync

# 2. Migrasi database
uv run python manage.py migrate

# 3. Buat superuser (admin)
uv run python manage.py createsuperuser
# Username: admin, Password: admin123

# 4. Jalankan server
uv run python manage.py runserver
```

Buka: **http://127.0.0.1:8000**

## 🔗 URL Utama

- **Home**: `/`
- **Login Admin**: `/login-admin/`
- **Login Pengunjung**: `/login-pengunjung/`
- **Register**: `/register/`
- **Admin Dashboard**: `/admin-dashboard/`
- **Pengunjung Dashboard**: `/dashboard/`

## 📊 Model Data

**Tema**: nama_tema  
**Buku**: judul, penulis, deskripsi, tema (FK), gambar (ImageField), status (Boolean), tanggal_dibuat, created_by (FK User)  
**Peminjaman**: user (FK), buku (FK), tanggal_pinjam, tanggal_kembali (nullable), status ('dipinjam'/'dikembalikan')

## 🔒 Security

- Custom decorators: `@admin_required`, `@pengunjung_required`
- Validasi: buku tidak bisa dipinjam jika status=False
- Role-based access control
- CSRF protection

## 📁 Struktur

```
library/
├── config/              # Settings & URLs
├── perpustakaan/        # Main app
│   ├── templates/       # HTML templates
│   ├── static/          # Static files
│   ├── models.py        # Data models
│   ├── views.py         # Views (CBV & FBV)
│   ├── forms.py         # Forms
│   ├── decorators.py    # Custom decorators
│   └── urls.py          # URL routing
├── media/buku/          # Uploaded images
└── db.sqlite3           # Database
```

## 🎯 Quick Test

1. **Login Admin**: `/login-admin/` → Tambah tema & buku di dashboard
2. **Login Pengunjung**: `/register/` → Lihat buku → Pinjam buku → Kembalikan di profile

---

**Happy Coding! 🚀** Dibuat dengan Django + Tailwind CSS + uv
