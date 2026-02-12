#!/usr/bin/env python3
"""
Script untuk membuat sample data (admin, pengunjung, tema, dan buku)
Jalankan dengan: uv run python create_sample_data.py
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from perpustakaan.models import Tema, Buku

def create_sample_data():
    print("🔄 Membuat sample data...\n")

    # 1. Create Admin User
    if not User.objects.filter(username='admin').exists():
        admin = User.objects.create_superuser(
            username='admin',
            email='admin@perpustakaan.com',
            password='admin123',
            first_name='Admin',
            last_name='Perpustakaan'
        )
        print(f"✅ Admin created: username='admin', password='admin123'")
    else:
        print("ℹ️  Admin already exists")

    # 2. Create Pengunjung Users
    pengunjung_data = [
        {'username': 'budi', 'email': 'budi@example.com', 'password': 'budi123', 'first_name': 'Budi', 'last_name': 'Santoso'},
        {'username': 'ani', 'email': 'ani@example.com', 'password': 'ani123', 'first_name': 'Ani', 'last_name': 'Wijaya'},
        {'username': 'charlie', 'email': 'charlie@example.com', 'password': 'charlie123', 'first_name': 'Charlie', 'last_name': 'Brown'},
    ]

    for data in pengunjung_data:
        if not User.objects.filter(username=data['username']).exists():
            User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                is_staff=False
            )
            print(f"✅ Pengunjung created: username='{data['username']}', password='{data['password']}'")
        else:
            print(f"ℹ️  Pengunjung '{data['username']}' already exists")

    print()

    # 3. Create Tema
    tema_list = [
        'Fiksi',
        'Non-Fiksi',
        'Sejarah',
        'Sains & Teknologi',
        'Biografi',
        'Anak-Anak',
        'Komik',
        'Pengembangan Diri',
    ]

    created_tema = {}
    for nama_tema in tema_list:
        tema, created = Tema.objects.get_or_create(nama_tema=nama_tema)
        created_tema[nama_tema] = tema
        if created:
            print(f"✅ Tema created: {nama_tema}")
        else:
            print(f"ℹ️  Tema '{nama_tema}' already exists")

    print()

    # 4. Create Buku
    admin_user = User.objects.get(username='admin')

    buku_data = [
        {
            'judul': 'Laskar Pelangi',
            'penulis': 'Andrea Hirata',
            'deskripsi': 'Novel tentang perjuangan anak-anak Belitung untuk menempuh pendidikan di tengah keterbatasan.',
            'tema': 'Fiksi',
            'status': True
        },
        {
            'judul': 'Sapiens: A Brief History of Humankind',
            'penulis': 'Yuval Noah Harari',
            'deskripsi': 'Sebuah buku yang mengulas sejarah evolusi manusia dari zaman purba hingga era modern.',
            'tema': 'Sejarah',
            'status': True
        },
        {
            'judul': 'Clean Code',
            'penulis': 'Robert C. Martin',
            'deskripsi': 'Panduan praktis untuk menulis kode yang bersih, mudah dibaca, dan maintainable.',
            'tema': 'Sains & Teknologi',
            'status': True
        },
        {
            'judul': 'The Diary of a Young Girl',
            'penulis': 'Anne Frank',
            'deskripsi': 'Catatan harian Anne Frank selama bersembunyi dari Nazi di Amsterdam.',
            'tema': 'Biografi',
            'status': True
        },
        {
            'judul': 'Harry Potter and the Philosopher\'s Stone',
            'penulis': 'J.K. Rowling',
            'deskripsi': 'Petualangan Harry Potter di tahun pertamanya di Hogwarts School of Witchcraft and Wizardry.',
            'tema': 'Fiksi',
            'status': True
        },
        {
            'judul': 'Atomic Habits',
            'penulis': 'James Clear',
            'deskripsi': 'Panduan praktis untuk membangun kebiasaan baik dan menghilangkan kebiasaan buruk.',
            'tema': 'Pengembangan Diri',
            'status': True
        },
        {
            'judul': 'One Piece Vol. 1',
            'penulis': 'Eiichiro Oda',
            'deskripsi': 'Petualangan Monkey D. Luffy untuk menjadi Raja Bajak Laut.',
            'tema': 'Komik',
            'status': True
        },
        {
            'judul': 'The Little Prince',
            'penulis': 'Antoine de Saint-Exupéry',
            'deskripsi': 'Kisah Pangeran Kecil yang mengajarkan nilai-nilai kehidupan.',
            'tema': 'Anak-Anak',
            'status': True
        },
        {
            'judul': 'Brief Answers to the Big Questions',
            'penulis': 'Stephen Hawking',
            'deskripsi': 'Jawaban singkat Stephen Hawking tentang pertanyaan-pertanyaan besar tentang alam semesta.',
            'tema': 'Sains & Teknologi',
            'status': True
        },
        {
            'judul': 'Thinking, Fast and Slow',
            'penulis': 'Daniel Kahneman',
            'deskripsi': 'Buku tentang dua sistem berpikir manusia dan bagaimana keduanya mempengaruhi keputusan kita.',
            'tema': 'Non-Fiksi',
            'status': True
        },
        {
            'judul': 'Bumi',
            'penulis': 'Tere Liye',
            'deskripsi': 'Novel fantasi tentang petualangan Raib, Seli, dan Ali di dunia paralel.',
            'tema': 'Fiksi',
            'status': True
        },
        {
            'judul': 'Filosofi Teras',
            'penulis': 'Henry Manampiring',
            'deskripsi': 'Pengantar filsafat Stoicism untuk kehidupan modern.',
            'tema': 'Pengembangan Diri',
            'status': True
        },
    ]

    for data in buku_data:
        tema_obj = created_tema[data['tema']]
        buku, created = Buku.objects.get_or_create(
            judul=data['judul'],
            defaults={
                'penulis': data['penulis'],
                'deskripsi': data['deskripsi'],
                'tema': tema_obj,
                'status': data['status'],
                'created_by': admin_user
            }
        )
        if created:
            print(f"✅ Buku created: {data['judul']} by {data['penulis']}")
        else:
            print(f"ℹ️  Buku '{data['judul']}' already exists")

    print("\n" + "="*60)
    print("✅ Sample data berhasil dibuat!")
    print("="*60)
    print("\n📝 Login Credentials:")
    print("\n👨‍💼 ADMIN:")
    print("   Username: admin")
    print("   Password: admin123")
    print("\n👥 PENGUNJUNG:")
    print("   Username: budi    | Password: budi123")
    print("   Username: ani     | Password: ani123")
    print("   Username: charlie | Password: charlie123")
    print("\n🚀 Silakan jalankan server dengan:")
    print("   uv run python manage.py runserver")
    print("\n🌐 Kemudian buka: http://127.0.0.1:8000")
    print("="*60)

if __name__ == '__main__':
    create_sample_data()
