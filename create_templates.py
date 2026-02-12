#!/usr/bin/env python3
"""
Script untuk membuat semua template yang tersisa
"""

import os

templates = {
    'profile.html': '''{% extends 'perpustakaan/base.html' %}

{% block title %}Profile{% endblock %}

{% block content %}
<div class="min-h-screen bg-gray-100">
    <nav class="bg-green-600 text-white shadow-lg">
        <div class="container mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold">Perpustakaan Digital</h1>
            <div class="space-x-4">
                <a href="{% url 'dashboard' %}" class="hover:text-yellow-300">Dashboard</a>
                <a href="{% url 'buku_list' %}" class="hover:text-yellow-300">Buku</a>
                <a href="{% url 'profile' %}" class="hover:text-yellow-300">Profile</a>
                <a href="{% url 'logout' %}" class="hover:text-yellow-300">Logout</a>
            </div>
        </div>
    </nav>

    <div class="container mx-auto px-4 py-8">
        {% if messages %}
            {% for message in messages %}
                <div class="mb-4 p-4 rounded-lg {% if message.tags == 'error' %}bg-red-100 text-red-700{% else %}bg-green-100 text-green-700{% endif %}">
                    {{ message }}
                </div>
            {% endfor %}
        {% endif %}

        <h1 class="text-3xl font-bold text-gray-800 mb-8">Profile Saya</h1>

        <!-- Profile Form -->
        <div class="bg-white p-8 rounded-lg shadow-lg mb-8">
            <h2 class="text-2xl font-bold text-gray-800 mb-6">Informasi Profile</h2>
            <form method="post" class="space-y-6">
                {% csrf_token %}
                {% for field in form %}
                    <div>
                        <label class="block text-gray-700 font-bold mb-2">{{ field.label }}</label>
                        {{ field }}
                        {% if field.errors %}
                            {% for error in field.errors %}
                                <p class="text-red-500 text-sm mt-1">{{ error }}</p>
                            {% endfor %}
                        {% endif %}
                    </div>
                {% endfor %}
                <button type="submit" class="bg-green-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-green-600 transition">
                    Update Profile
                </button>
            </form>
        </div>

        <!-- Peminjaman Aktif -->
        <div class="bg-white p-8 rounded-lg shadow-lg mb-8">
            <h2 class="text-2xl font-bold text-gray-800 mb-6">Buku yang Sedang Dipinjam</h2>
            {% if peminjaman_aktif %}
                <div class="space-y-4">
                    {% for peminjaman in peminjaman_aktif %}
                    <div class="border rounded-lg p-4 flex justify-between items-center">
                        <div>
                            <h3 class="font-bold text-gray-800">{{ peminjaman.buku.judul }}</h3>
                            <p class="text-sm text-gray-600">Penulis: {{ peminjaman.buku.penulis }}</p>
                            <p class="text-sm text-gray-600">Dipinjam: {{ peminjaman.tanggal_pinjam|date:"d M Y H:i" }}</p>
                        </div>
                        <a href="{% url 'kembalikan_buku' peminjaman.pk %}" class="bg-yellow-500 text-white px-4 py-2 rounded-lg hover:bg-yellow-600 transition">
                            Kembalikan
                        </a>
                    </div>
                    {% endfor %}
                </div>
            {% else %}
                <p class="text-gray-500 text-center py-8">Anda belum meminjam buku</p>
            {% endif %}
        </div>

        <!-- Riwayat Peminjaman -->
        <div class="bg-white p-8 rounded-lg shadow-lg">
            <h2 class="text-2xl font-bold text-gray-800 mb-6">Riwayat Peminjaman</h2>
            {% if riwayat_peminjaman %}
                <div class="overflow-x-auto">
                    <table class="w-full">
                        <thead>
                            <tr class="border-b">
                                <th class="text-left py-3 px-4">Buku</th>
                                <th class="text-left py-3 px-4">Penulis</th>
                                <th class="text-left py-3 px-4">Tanggal Pinjam</th>
                                <th class="text-left py-3 px-4">Tanggal Kembali</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for peminjaman in riwayat_peminjaman %}
                            <tr class="border-b hover:bg-gray-50">
                                <td class="py-3 px-4">{{ peminjaman.buku.judul }}</td>
                                <td class="py-3 px-4">{{ peminjaman.buku.penulis }}</td>
                                <td class="py-3 px-4">{{ peminjaman.tanggal_pinjam|date:"d M Y" }}</td>
                                <td class="py-3 px-4">{{ peminjaman.tanggal_kembali|date:"d M Y" }}</td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            {% else %}
                <p class="text-gray-500 text-center py-8">Belum ada riwayat peminjaman</p>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}''',

    'buku_list.html': '''{% extends 'perpustakaan/base.html' %}

{% block title %}Daftar Buku{% endblock %}

{% block content %}
<div class="min-h-screen bg-gray-100">
    <nav class="bg-green-600 text-white shadow-lg">
        <div class="container mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold">Perpustakaan Digital</h1>
            <div class="space-x-4">
                <a href="{% url 'dashboard' %}" class="hover:text-yellow-300">Dashboard</a>
                <a href="{% url 'buku_list' %}" class="hover:text-yellow-300">Buku</a>
                <a href="{% url 'profile' %}" class="hover:text-yellow-300">Profile</a>
                <a href="{% url 'logout' %}" class="hover:text-yellow-300">Logout</a>
            </div>
        </div>
    </nav>

    <div class="container mx-auto px-4 py-8">
        <h1 class="text-3xl font-bold text-gray-800 mb-8">Daftar Buku</h1>

        <!-- Search and Filter -->
        <div class="bg-white p-6 rounded-lg shadow-lg mb-8">
            <form method="get" class="grid grid-cols-1 md:grid-cols-3 gap-4">
                <input type="text" name="search" value="{{ request.GET.search }}" placeholder="Cari judul atau penulis..." class="px-4 py-2 border rounded-lg focus:ring-2 focus:ring-green-500">
                <select name="tema" class="px-4 py-2 border rounded-lg focus:ring-2 focus:ring-green-500">
                    <option value="">Semua Tema</option>
                    {% for tema in tema_list %}
                        <option value="{{ tema.id }}" {% if request.GET.tema == tema.id|stringformat:"i" %}selected{% endif %}>{{ tema.nama_tema }}</option>
                    {% endfor %}
                </select>
                <button type="submit" class="bg-green-500 text-white px-6 py-2 rounded-lg hover:bg-green-600 transition">
                    Cari
                </button>
            </form>
        </div>

        <!-- Books Grid -->
        <div class="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-4 gap-6">
            {% for buku in buku_list %}
            <div class="bg-white rounded-lg shadow-lg overflow-hidden">
                {% if buku.gambar %}
                    <img src="{{ buku.gambar.url }}" alt="{{ buku.judul }}" class="w-full h-48 object-cover">
                {% else %}
                    <div class="w-full h-48 bg-gray-300 flex items-center justify-center">
                        <span class="text-gray-500">No Image</span>
                    </div>
                {% endif %}
                <div class="p-4">
                    <span class="text-xs text-gray-500">{{ buku.tema.nama_tema }}</span>
                    <h3 class="font-bold text-gray-800 mb-2 truncate">{{ buku.judul }}</h3>
                    <p class="text-sm text-gray-600 mb-2">{{ buku.penulis }}</p>
                    <span class="inline-block px-3 py-1 rounded-full text-xs font-bold {% if buku.status %}bg-green-100 text-green-700{% else %}bg-red-100 text-red-700{% endif %}">
                        {{ buku.status_display }}
                    </span>
                    <a href="{% url 'buku_detail' buku.pk %}" class="block mt-4 bg-green-500 text-white text-center py-2 rounded-lg hover:bg-green-600 transition">
                        Lihat Detail
                    </a>
                </div>
            </div>
            {% empty %}
            <p class="col-span-4 text-center text-gray-500 py-8">Tidak ada buku ditemukan</p>
            {% endfor %}
        </div>

        <!-- Pagination -->
        {% if is_paginated %}
        <div class="mt-8 flex justify-center">
            <div class="space-x-2">
                {% if page_obj.has_previous %}
                    <a href="?page=1" class="px-4 py-2 bg-white rounded-lg shadow hover:bg-gray-100">First</a>
                    <a href="?page={{ page_obj.previous_page_number }}" class="px-4 py-2 bg-white rounded-lg shadow hover:bg-gray-100">Previous</a>
                {% endif %}
                <span class="px-4 py-2 bg-green-500 text-white rounded-lg">{{ page_obj.number }}</span>
                {% if page_obj.has_next %}
                    <a href="?page={{ page_obj.next_page_number }}" class="px-4 py-2 bg-white rounded-lg shadow hover:bg-gray-100">Next</a>
                    <a href="?page={{ page_obj.paginator.num_pages }}" class="px-4 py-2 bg-white rounded-lg shadow hover:bg-gray-100">Last</a>
                {% endif %}
            </div>
        </div>
        {% endif %}
    </div>
</div>
{% endblock %}''',

    'buku_detail.html': '''{% extends 'perpustakaan/base.html' %}

{% block title %}{{ buku.judul }}{% endblock %}

{% block content %}
<div class="min-h-screen bg-gray-100">
    <nav class="bg-green-600 text-white shadow-lg">
        <div class="container mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold">Perpustakaan Digital</h1>
            <div class="space-x-4">
                <a href="{% url 'dashboard' %}" class="hover:text-yellow-300">Dashboard</a>
                <a href="{% url 'buku_list' %}" class="hover:text-yellow-300">Buku</a>
                <a href="{% url 'profile' %}" class="hover:text-yellow-300">Profile</a>
                <a href="{% url 'logout' %}" class="hover:text-yellow-300">Logout</a>
            </div>
        </div>
    </nav>

    <div class="container mx-auto px-4 py-8">
        {% if messages %}
            {% for message in messages %}
                <div class="mb-4 p-4 rounded-lg {% if message.tags == 'error' %}bg-red-100 text-red-700{% else %}bg-green-100 text-green-700{% endif %}">
                    {{ message }}
                </div>
            {% endfor %}
        {% endif %}

        <div class="bg-white rounded-lg shadow-lg overflow-hidden">
            <div class="grid grid-cols-1 md:grid-cols-3 gap-8 p-8">
                <div>
                    {% if buku.gambar %}
                        <img src="{{ buku.gambar.url }}" alt="{{ buku.judul }}" class="w-full rounded-lg shadow-lg">
                    {% else %}
                        <div class="w-full h-96 bg-gray-300 rounded-lg flex items-center justify-center">
                            <span class="text-gray-500">No Image</span>
                        </div>
                    {% endif %}
                </div>
                <div class="md:col-span-2">
                    <span class="inline-block px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm font-bold mb-4">
                        {{ buku.tema.nama_tema }}
                    </span>
                    <h1 class="text-4xl font-bold text-gray-800 mb-4">{{ buku.judul }}</h1>
                    <p class="text-xl text-gray-600 mb-6">oleh {{ buku.penulis }}</p>

                    <div class="mb-6">
                        <h2 class="text-xl font-bold text-gray-800 mb-2">Deskripsi</h2>
                        <p class="text-gray-700 leading-relaxed">{{ buku.deskripsi }}</p>
                    </div>

                    <div class="mb-6">
                        <h2 class="text-xl font-bold text-gray-800 mb-2">Status</h2>
                        <span class="inline-block px-4 py-2 rounded-full text-sm font-bold {% if buku.status %}bg-green-100 text-green-700{% else %}bg-red-100 text-red-700{% endif %}">
                            {{ buku.status_display }}
                        </span>
                    </div>

                    <div class="mb-6">
                        <p class="text-gray-600">Ditambahkan: {{ buku.tanggal_dibuat|date:"d M Y" }}</p>
                    </div>

                    {% if buku.status %}
                        {% if not sudah_dipinjam %}
                            <a href="{% url 'pinjam_buku' buku.pk %}" class="inline-block bg-green-500 text-white px-8 py-3 rounded-lg font-bold hover:bg-green-600 transition">
                                Pinjam Buku
                            </a>
                        {% else %}
                            <button disabled class="inline-block bg-gray-300 text-gray-600 px-8 py-3 rounded-lg font-bold cursor-not-allowed">
                                Sudah Dipinjam
                            </button>
                        {% endif %}
                    {% else %}
                        <button disabled class="inline-block bg-red-300 text-red-700 px-8 py-3 rounded-lg font-bold cursor-not-allowed">
                            Tidak Tersedia
                        </button>
                    {% endif %}

                    <a href="{% url 'buku_list' %}" class="inline-block ml-4 bg-gray-500 text-white px-8 py-3 rounded-lg font-bold hover:bg-gray-600 transition">
                        Kembali
                    </a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',
}

# Create templates
base_path = 'perpustakaan/templates/perpustakaan'
os.makedirs(base_path, exist_ok=True)

for filename, content in templates.items():
    filepath = os.path.join(base_path, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Created: {filepath}')

print(f'\\n✅ Created {len(templates)} templates successfully!')
