# 🚀 Quick Reference - Perpustakaan Digital

## ⚡ Start Server
```bash
cd ~/library
uv run python manage.py runserver
```
**URL**: http://127.0.0.1:8000

---

## 👥 Login Credentials

### 👨‍💼 Admin
- **URL**: `/login-admin/`
- **User**: `admin`
- **Pass**: `admin123`

### 👤 Pengunjung
- **URL**: `/login-pengunjung/`
- **Users**:
  - `budi` / `budi123`
  - `ani` / `ani123`
  - `charlie` / `charlie123`

---

## 🔗 Important URLs

### Public
- `/` - Home
- `/login-admin/` - Login Admin
- `/login-pengunjung/` - Login Pengunjung
- `/register/` - Registrasi
- `/logout/` - Logout

### Admin
- `/admin-dashboard/` - Dashboard
- `/admin-profile/` - Profile
- `/admin/tema/` - Kelola Tema
- `/admin/buku/` - Kelola Buku
- `/admin/peminjaman/` - Kelola Peminjaman

### Pengunjung
- `/dashboard/` - Dashboard
- `/buku/` - Lihat Buku
- `/buku/<id>/` - Detail Buku
- `/profile/` - Profile

---

## 📊 Database Info

- **DB Type**: SQLite3
- **Location**: `db.sqlite3`
- **Models**: Tema, Buku, Peminjaman

### Sample Data
- ✅ 1 Admin
- ✅ 3 Pengunjung
- ✅ 8 Tema
- ✅ 12 Buku

---

## 🛠 Common Commands

### Django Management
```bash
# Run server
uv run python manage.py runserver

# Create migrations
uv run python manage.py makemigrations

# Apply migrations
uv run python manage.py migrate

# Create superuser
uv run python manage.py createsuperuser

# Django shell
uv run python manage.py shell
```

### Database Commands
```bash
# Reset database
rm db.sqlite3
uv run python manage.py migrate

# Recreate sample data
uv run python create_sample_data.py
```

### Package Management
```bash
# Add package
uv add package-name

# Remove package
uv remove package-name

# Sync dependencies
uv sync
```

---

## 📁 Project Structure

```
library/
├── config/              # Django settings
├── perpustakaan/        # Main app
│   ├── models.py        # Tema, Buku, Peminjaman
│   ├── views.py         # 20+ views
│   ├── forms.py         # 5 forms
│   ├── urls.py          # URL routing
│   ├── decorators.py    # Custom decorators
│   └── templates/       # 15 HTML files
├── media/buku/          # Uploaded images
├── db.sqlite3           # Database
└── manage.py            # Django CLI
```

---

## 🎯 Quick Testing

### Test Admin Flow
1. Login `/login-admin/` → `admin`/`admin123`
2. Add tema: `/admin/tema/`
3. Add buku: `/admin/buku/`
4. View dashboard statistics

### Test Pengunjung Flow
1. Login `/login-pengunjung/` → `budi`/`budi123`
2. Browse books: `/buku/`
3. Borrow book: Click detail → "Pinjam Buku"
4. Return book: `/profile/` → "Kembalikan"

---

## 🐛 Troubleshooting

### Server won't start
```bash
# Check if port 8000 is in use
lsof -i :8000

# Kill process
kill -9 <PID>
```

### Can't login
```bash
# Reset password
uv run python manage.py shell
>>> from django.contrib.auth.models import User
>>> user = User.objects.get(username='admin')
>>> user.set_password('admin123')
>>> user.save()
```

### Images not showing
```bash
# Ensure media folder exists
mkdir -p media/buku

# Check settings.py
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

---

## 📚 Documentation Files

- `README.md` - Full documentation
- `SETUP_GUIDE.md` - Setup & testing guide
- `PROJECT_SUMMARY.md` - Project overview
- `QUICK_REFERENCE.md` - This file

---

## 🎨 UI Colors

- **Primary**: `#10b981` (Green)
- **Secondary**: `#fbbf24` (Yellow)
- **Success**: Green badges (Tersedia)
- **Error**: Red badges (Dipinjam)

---

## 📝 Key Features

### Admin
✅ Dashboard dengan statistik
✅ CRUD Tema & Buku
✅ View semua peminjaman
✅ Toggle status buku
✅ Profile management

### Pengunjung
✅ Browse & search buku
✅ Filter by tema
✅ Pinjam & kembalikan buku
✅ View peminjaman aktif & riwayat
✅ Profile management

---

## 🚀 Ready to Start!

1. `uv run python manage.py runserver`
2. Open http://127.0.0.1:8000
3. Login as admin or pengunjung
4. Enjoy! 🎉

---

**For detailed guides, see README.md & SETUP_GUIDE.md**
