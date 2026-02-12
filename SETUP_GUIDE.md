# 🚀 Panduan Setup & Testing - Perpustakaan Digital

## ⚡ Quick Start (5 Menit)

### 1. Setup Project

```bash
# Masuk ke folder project
cd ~/library

# Install dependencies (sudah diinstall)
uv sync

# Database migration (sudah dilakukan)
uv run python manage.py migrate

# Generate sample data (sudah dilakukan)
uv run python create_sample_data.py
```

### 2. Jalankan Server

```bash
uv run python manage.py runserver
```

Buka browser: **http://127.0.0.1:8000**

## 👥 Login Credentials

### 👨‍💼 Admin
- **URL**: http://127.0.0.1:8000/login-admin/
- **Username**: `admin`
- **Password**: `admin123`

### 👤 Pengunjung
- **URL**: http://127.0.0.1:8000/login-pengunjung/
- **Username**: `budi` (atau `ani`, `charlie`)
- **Password**: `budi123` (atau `ani123`, `charlie123`)

## 🧪 Testing Scenarios

### Test 1: Login & Dashboard Admin

1. Buka http://127.0.0.1:8000/login-admin/
2. Login dengan `admin` / `admin123`
3. ✅ Harus redirect ke `/admin-dashboard/`
4. ✅ Lihat statistik (Total Buku: 12, Buku Tersedia: 12)
5. ✅ Lihat peminjaman terbaru (masih kosong)

### Test 2: Kelola Tema (Admin)

1. Login sebagai admin
2. Klik **"Kelola Tema"** di sidebar
3. ✅ Lihat 8 tema yang sudah ada
4. Klik **"+ Tambah Tema"**
5. Masukkan nama: `Teknologi Web`
6. Klik **"Simpan"**
7. ✅ Tema baru muncul di list

### Test 3: Kelola Buku (Admin)

1. Login sebagai admin
2. Klik **"Kelola Buku"** di sidebar
3. ✅ Lihat 12 buku dalam card layout
4. Klik **"+ Tambah Buku"**
5. Isi form:
   - Judul: `Django for Beginners`
   - Penulis: `William S. Vincent`
   - Deskripsi: `Panduan lengkap Django untuk pemula`
   - Tema: `Sains & Teknologi`
   - Gambar: (opsional, skip jika tidak ada)
   - Status: ✅ (centang untuk tersedia)
6. Klik **"Simpan"**
7. ✅ Buku baru muncul di list

### Test 4: Edit & Delete Buku (Admin)

1. Dari halaman **Kelola Buku**
2. Pilih buku apa saja
3. Klik **"Edit"**
4. Ubah deskripsi
5. Klik **"Simpan"**
6. ✅ Perubahan tersimpan
7. Klik **"Toggle Status"** untuk mengubah status
8. ✅ Status berubah (Hijau ↔ Merah)

### Test 5: Profile Admin

1. Login sebagai admin
2. Klik **"Profile"** di navbar
3. ✅ Lihat statistik personal:
   - Buku Ditambahkan: 12
   - Peminjaman Aktif: 0
4. Edit profile (ubah first name, last name, email)
5. Klik **"Update Profile"**
6. ✅ Data tersimpan

### Test 6: Login Pengunjung

1. Logout dari admin
2. Buka http://127.0.0.1:8000/login-pengunjung/
3. Login dengan `budi` / `budi123`
4. ✅ Harus redirect ke `/dashboard/`
5. ✅ Lihat 8 buku tersedia di dashboard

### Test 7: Lihat & Search Buku (Pengunjung)

1. Login sebagai `budi`
2. Klik **"Buku"** di navbar
3. ✅ Lihat semua buku dalam card layout
4. Test search:
   - Ketik `harry` di search box
   - Klik **"Cari"**
   - ✅ Muncul "Harry Potter and the Philosopher's Stone"
5. Test filter tema:
   - Pilih **"Fiksi"** dari dropdown
   - Klik **"Cari"**
   - ✅ Hanya buku fiksi yang muncul

### Test 8: Pinjam Buku (Pengunjung)

1. Login sebagai `budi`
2. Buka **"Buku"**
3. Klik buku **"Clean Code"**
4. ✅ Lihat detail lengkap (gambar, deskripsi, status)
5. ✅ Badge status: **"Tersedia"** (hijau)
6. Klik **"Pinjam Buku"**
7. ✅ Muncul pesan sukses
8. ✅ Redirect ke `/profile/`
9. ✅ Buku muncul di **"Buku yang Sedang Dipinjam"**

### Test 9: Validasi Peminjaman

1. Masih login sebagai `budi`
2. Coba pinjam **"Clean Code"** lagi
3. ✅ Muncul error: "Anda sudah meminjam buku ini!"
4. Login sebagai `ani`
5. Coba pinjam **"Clean Code"**
6. ✅ Muncul error: "Buku ini sedang dipinjam!"
7. ✅ Badge status di detail buku: **"Dipinjam"** (merah)

### Test 10: Kembalikan Buku

1. Login sebagai `budi`
2. Pergi ke **"Profile"**
3. ✅ Lihat **"Clean Code"** di peminjaman aktif
4. Klik **"Kembalikan"**
5. ✅ Muncul pesan sukses
6. ✅ Buku pindah ke **"Riwayat Peminjaman"**
7. Login sebagai `ani`, coba pinjam lagi
8. ✅ Sekarang bisa dipinjam (status = Tersedia)

### Test 11: Profile Pengunjung

1. Login sebagai `budi`
2. Pinjam 2-3 buku berbeda
3. Kembalikan 1 buku
4. Pergi ke **"Profile"**
5. ✅ Lihat buku yang masih dipinjam
6. ✅ Lihat riwayat peminjaman
7. Edit profile (username, email)
8. Klik **"Update Profile"**
9. ✅ Data tersimpan

### Test 12: Admin Melihat Peminjaman

1. Login sebagai admin
2. Klik **"Kelola Peminjaman"** di sidebar
3. ✅ Lihat semua peminjaman dari semua user
4. ✅ Filter berdasarkan status:
   - Pilih **"Dipinjam"**
   - Klik **"Filter"**
   - ✅ Hanya peminjaman aktif yang muncul
5. ✅ Lihat detail: user, buku, tanggal pinjam, tanggal kembali, status

### Test 13: Role Validation

1. Login sebagai admin di `/login-pengunjung/`
2. ✅ Muncul error: "Anda adalah admin! Silakan login di halaman admin."
3. Login sebagai pengunjung di `/login-admin/`
4. ✅ Muncul error: "Anda bukan admin! Silakan login sebagai pengunjung."
5. Login sebagai pengunjung, coba akses `/admin-dashboard/` via URL
6. ✅ Redirect dengan error: "Anda tidak memiliki akses ke halaman admin!"

### Test 14: Registrasi User Baru

1. Logout dari semua akun
2. Buka http://127.0.0.1:8000/register/
3. Isi form:
   - Username: `diana`
   - Email: `diana@example.com`
   - Password: `diana123`
   - Confirm Password: `diana123`
4. Klik **"Daftar"**
5. ✅ Muncul pesan: "Registrasi berhasil! Silakan login."
6. Login dengan `diana` / `diana123`
7. ✅ Berhasil masuk ke dashboard pengunjung

## 🎨 UI/UX Testing

### Visual Check
- ✅ Warna primary (hijau) dan secondary (kuning) konsisten
- ✅ Navbar responsif di mobile
- ✅ Card buku rapi dan readable
- ✅ Badge status (hijau/merah) jelas terlihat
- ✅ Form input dengan Tailwind styling
- ✅ Hover effects bekerja

### Responsive Design
1. Buka di mobile view (F12 → Toggle device toolbar)
2. ✅ Navbar collapse
3. ✅ Card grid adjust
4. ✅ Table scroll horizontal
5. ✅ Form tetap readable

## 🐛 Common Issues

### Issue: Gambar buku tidak muncul
**Solution**:
```bash
# Pastikan folder media ada
mkdir -p media/buku

# Pastikan MEDIA_URL dan MEDIA_ROOT sudah di-set
# Cek config/settings.py baris 118-120
```

### Issue: Tidak bisa login
**Solution**:
```bash
# Reset password user
uv run python manage.py shell
>>> from django.contrib.auth.models import User
>>> user = User.objects.get(username='admin')
>>> user.set_password('admin123')
>>> user.save()
>>> exit()
```

### Issue: Tailwind tidak load
**Solution**: Cek internet connection (Tailwind dari CDN)

## 📊 Expected Results

Setelah semua testing:
- ✅ Admin: 1 user (admin)
- ✅ Pengunjung: 4 users (budi, ani, charlie, diana)
- ✅ Tema: 9 tema (8 default + 1 baru)
- ✅ Buku: 13 buku (12 default + 1 baru)
- ✅ Peminjaman: Beberapa peminjaman dengan status dipinjam/dikembalikan

## 🎯 Next Steps

Setelah testing selesai:
1. ✅ Semua fitur berfungsi dengan baik
2. 📸 Screenshot hasil untuk dokumentasi
3. 🎨 (Opsional) Upload gambar buku untuk UI lebih menarik
4. 🚀 (Opsional) Deploy ke production (Railway, Vercel, dsb)

## 📞 Support

Jika ada issue atau pertanyaan:
- Check README.md
- Check SETUP_GUIDE.md (file ini)
- Review code di models.py, views.py, forms.py

---

**Happy Testing! 🎉**
