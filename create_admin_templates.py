#!/usr/bin/env python3
"""
Script untuk membuat template admin CRUD
"""

import os

admin_sidebar = '''<aside class="w-64 bg-white h-screen shadow-lg">
    <div class="p-6">
        <h2 class="text-xl font-bold text-gray-800 mb-6">Menu Admin</h2>
        <ul class="space-y-2">
            <li>
                <a href="{% url 'admin_dashboard' %}" class="block px-4 py-2 text-gray-700 hover:bg-gray-100 rounded-lg">
                    Dashboard
                </a>
            </li>
            <li>
                <a href="{% url 'tema_list' %}" class="block px-4 py-2 text-gray-700 hover:bg-gray-100 rounded-lg">
                    Kelola Tema
                </a>
            </li>
            <li>
                <a href="{% url 'buku_list_admin' %}" class="block px-4 py-2 text-gray-700 hover:bg-gray-100 rounded-lg">
                    Kelola Buku
                </a>
            </li>
            <li>
                <a href="{% url 'peminjaman_list_admin' %}" class="block px-4 py-2 text-gray-700 hover:bg-gray-100 rounded-lg">
                    Kelola Peminjaman
                </a>
            </li>
        </ul>
    </div>
</aside>'''

templates = {
    'tema_list.html': f'''{{% extends 'perpustakaan/base.html' %}}

{{% block title %}}Kelola Tema{{% endblock %}}

{{% block content %}}
<div class="min-h-screen bg-gray-100">
    <nav class="bg-green-600 text-white shadow-lg">
        <div class="container mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold">Perpustakaan - Admin</h1>
            <div class="space-x-4">
                <a href="{{% url 'admin_dashboard' %}}" class="hover:text-yellow-300">Dashboard</a>
                <a href="{{% url 'admin_profile' %}}" class="hover:text-yellow-300">Profile</a>
                <a href="{{% url 'logout' %}}" class="hover:text-yellow-300">Logout</a>
            </div>
        </div>
    </nav>

    <div class="flex">
        {admin_sidebar}

        <main class="flex-1 p-8">
            {{% if messages %}}
                {{% for message in messages %}}
                    <div class="mb-4 p-4 rounded-lg {{% if message.tags == 'error' %}}bg-red-100 text-red-700{{% else %}}bg-green-100 text-green-700{{% endif %}}">
                        {{{{ message }}}}
                    </div>
                {{% endfor %}}
            {{% endif %}}

            <div class="flex justify-between items-center mb-8">
                <h1 class="text-3xl font-bold text-gray-800">Kelola Tema</h1>
                <a href="{{% url 'tema_create' %}}" class="bg-green-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-green-600 transition">
                    + Tambah Tema
                </a>
            </div>

            <div class="bg-white rounded-lg shadow-lg overflow-hidden">
                <table class="w-full">
                    <thead class="bg-gray-50">
                        <tr>
                            <th class="text-left py-4 px-6">ID</th>
                            <th class="text-left py-4 px-6">Nama Tema</th>
                            <th class="text-left py-4 px-6">Jumlah Buku</th>
                            <th class="text-left py-4 px-6">Aksi</th>
                        </tr>
                    </thead>
                    <tbody>
                        {{% for tema in tema_list %}}
                        <tr class="border-b hover:bg-gray-50">
                            <td class="py-4 px-6">{{{{ tema.id }}}}</td>
                            <td class="py-4 px-6 font-bold">{{{{ tema.nama_tema }}}}</td>
                            <td class="py-4 px-6">{{{{ tema.buku.count }}}} buku</td>
                            <td class="py-4 px-6">
                                <a href="{{% url 'tema_update' tema.pk %}}" class="text-blue-600 hover:underline mr-4">Edit</a>
                                <a href="{{% url 'tema_delete' tema.pk %}}" class="text-red-600 hover:underline">Hapus</a>
                            </td>
                        </tr>
                        {{% empty %}}
                        <tr>
                            <td colspan="4" class="text-center py-8 text-gray-500">Belum ada tema</td>
                        </tr>
                        {{% endfor %}}
                    </tbody>
                </table>
            </div>
        </main>
    </div>
</div>
{{% endblock %}}''',

    'tema_form.html': f'''{{% extends 'perpustakaan/base.html' %}}

{{% block title %}}{{% if object %}}Edit{{% else %}}Tambah{{% endif %}} Tema{{% endblock %}}

{{% block content %}}
<div class="min-h-screen bg-gray-100">
    <nav class="bg-green-600 text-white shadow-lg">
        <div class="container mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold">Perpustakaan - Admin</h1>
            <div class="space-x-4">
                <a href="{{% url 'admin_dashboard' %}}" class="hover:text-yellow-300">Dashboard</a>
                <a href="{{% url 'admin_profile' %}}" class="hover:text-yellow-300">Profile</a>
                <a href="{{% url 'logout' %}}" class="hover:text-yellow-300">Logout</a>
            </div>
        </div>
    </nav>

    <div class="flex">
        {admin_sidebar}

        <main class="flex-1 p-8">
            <div class="max-w-2xl">
                <h1 class="text-3xl font-bold text-gray-800 mb-8">{{% if object %}}Edit{{% else %}}Tambah{{% endif %}} Tema</h1>

                <div class="bg-white p-8 rounded-lg shadow-lg">
                    <form method="post">
                        {{% csrf_token %}}
                        <div class="mb-6">
                            <label class="block text-gray-700 font-bold mb-2">Nama Tema</label>
                            {{{{ form.nama_tema }}}}
                            {{% if form.nama_tema.errors %}}
                                {{% for error in form.nama_tema.errors %}}
                                    <p class="text-red-500 text-sm mt-1">{{{{ error }}}}</p>
                                {{% endfor %}}
                            {{% endif %}}
                        </div>
                        <div class="flex space-x-4">
                            <button type="submit" class="bg-green-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-green-600 transition">
                                Simpan
                            </button>
                            <a href="{{% url 'tema_list' %}}" class="bg-gray-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-gray-600 transition">
                                Batal
                            </a>
                        </div>
                    </form>
                </div>
            </div>
        </main>
    </div>
</div>
{{% endblock %}}''',

    'tema_confirm_delete.html': f'''{{% extends 'perpustakaan/base.html' %}}

{{% block title %}}Hapus Tema{{% endblock %}}

{{% block content %}}
<div class="min-h-screen bg-gray-100">
    <nav class="bg-green-600 text-white shadow-lg">
        <div class="container mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold">Perpustakaan - Admin</h1>
            <div class="space-x-4">
                <a href="{{% url 'admin_dashboard' %}}" class="hover:text-yellow-300">Dashboard</a>
                <a href="{{% url 'admin_profile' %}}" class="hover:text-yellow-300">Profile</a>
                <a href="{{% url 'logout' %}}" class="hover:text-yellow-300">Logout</a>
            </div>
        </div>
    </nav>

    <div class="flex">
        {admin_sidebar}

        <main class="flex-1 p-8">
            <div class="max-w-2xl">
                <h1 class="text-3xl font-bold text-gray-800 mb-8">Hapus Tema</h1>

                <div class="bg-white p-8 rounded-lg shadow-lg">
                    <p class="text-xl mb-6">Apakah Anda yakin ingin menghapus tema <strong>{{{{ object.nama_tema }}}}</strong>?</p>
                    <p class="text-red-600 mb-6">Perhatian: Semua buku dengan tema ini akan ikut terhapus!</p>
                    <form method="post">
                        {{% csrf_token %}}
                        <div class="flex space-x-4">
                            <button type="submit" class="bg-red-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-red-600 transition">
                                Ya, Hapus
                            </button>
                            <a href="{{% url 'tema_list' %}}" class="bg-gray-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-gray-600 transition">
                                Batal
                            </a>
                        </div>
                    </form>
                </div>
            </div>
        </main>
    </div>
</div>
{{% endblock %}}''',

    'buku_list_admin.html': f'''{{% extends 'perpustakaan/base.html' %}}

{{% block title %}}Kelola Buku{{% endblock %}}

{{% block content %}}
<div class="min-h-screen bg-gray-100">
    <nav class="bg-green-600 text-white shadow-lg">
        <div class="container mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold">Perpustakaan - Admin</h1>
            <div class="space-x-4">
                <a href="{{% url 'admin_dashboard' %}}" class="hover:text-yellow-300">Dashboard</a>
                <a href="{{% url 'admin_profile' %}}" class="hover:text-yellow-300">Profile</a>
                <a href="{{% url 'logout' %}}" class="hover:text-yellow-300">Logout</a>
            </div>
        </div>
    </nav>

    <div class="flex">
        {admin_sidebar}

        <main class="flex-1 p-8">
            {{% if messages %}}
                {{% for message in messages %}}
                    <div class="mb-4 p-4 rounded-lg {{% if message.tags == 'error' %}}bg-red-100 text-red-700{{% else %}}bg-green-100 text-green-700{{% endif %}}">
                        {{{{ message }}}}
                    </div>
                {{% endfor %}}
            {{% endif %}}

            <div class="flex justify-between items-center mb-8">
                <h1 class="text-3xl font-bold text-gray-800">Kelola Buku</h1>
                <a href="{{% url 'buku_create' %}}" class="bg-green-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-green-600 transition">
                    + Tambah Buku
                </a>
            </div>

            <!-- Search and Filter -->
            <div class="bg-white p-6 rounded-lg shadow-lg mb-6">
                <form method="get" class="grid grid-cols-1 md:grid-cols-3 gap-4">
                    <input type="text" name="search" value="{{{{ request.GET.search }}}}" placeholder="Cari judul atau penulis..." class="px-4 py-2 border rounded-lg">
                    <select name="tema" class="px-4 py-2 border rounded-lg">
                        <option value="">Semua Tema</option>
                        {{% for tema in tema_list %}}
                            <option value="{{{{ tema.id }}}}" {{% if request.GET.tema == tema.id|stringformat:"i" %}}selected{{% endif %}}>{{{{ tema.nama_tema }}}}</option>
                        {{% endfor %}}
                    </select>
                    <button type="submit" class="bg-green-500 text-white px-6 py-2 rounded-lg hover:bg-green-600">
                        Cari
                    </button>
                </form>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-4 gap-6">
                {{% for buku in buku_list %}}
                <div class="bg-white rounded-lg shadow-lg overflow-hidden">
                    {{% if buku.gambar %}}
                        <img src="{{{{ buku.gambar.url }}}}" alt="{{{{ buku.judul }}}}" class="w-full h-48 object-cover">
                    {{% else %}}
                        <div class="w-full h-48 bg-gray-300 flex items-center justify-center">
                            <span class="text-gray-500">No Image</span>
                        </div>
                    {{% endif %}}
                    <div class="p-4">
                        <h3 class="font-bold text-gray-800 mb-2 truncate">{{{{ buku.judul }}}}</h3>
                        <p class="text-sm text-gray-600 mb-2">{{{{ buku.penulis }}}}</p>
                        <span class="inline-block px-3 py-1 rounded-full text-xs font-bold {{% if buku.status %}}bg-green-100 text-green-700{{% else %}}bg-red-100 text-red-700{{% endif %}}">
                            {{{{ buku.status_display }}}}
                        </span>
                        <div class="mt-4 space-y-2">
                            <a href="{{% url 'buku_update' buku.pk %}}" class="block bg-blue-500 text-white text-center py-2 rounded-lg hover:bg-blue-600">
                                Edit
                            </a>
                            <a href="{{% url 'toggle_buku_status' buku.pk %}}" class="block bg-yellow-500 text-white text-center py-2 rounded-lg hover:bg-yellow-600">
                                Toggle Status
                            </a>
                            <a href="{{% url 'buku_delete' buku.pk %}}" class="block bg-red-500 text-white text-center py-2 rounded-lg hover:bg-red-600">
                                Hapus
                            </a>
                        </div>
                    </div>
                </div>
                {{% empty %}}
                <p class="col-span-4 text-center text-gray-500 py-8">Tidak ada buku ditemukan</p>
                {{% endfor %}}
            </div>
        </main>
    </div>
</div>
{{% endblock %}}''',

    'buku_form.html': f'''{{% extends 'perpustakaan/base.html' %}}

{{% block title %}}{{% if object %}}Edit{{% else %}}Tambah{{% endif %}} Buku{{% endblock %}}

{{% block content %}}
<div class="min-h-screen bg-gray-100">
    <nav class="bg-green-600 text-white shadow-lg">
        <div class="container mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold">Perpustakaan - Admin</h1>
            <div class="space-x-4">
                <a href="{{% url 'admin_dashboard' %}}" class="hover:text-yellow-300">Dashboard</a>
                <a href="{{% url 'admin_profile' %}}" class="hover:text-yellow-300">Profile</a>
                <a href="{{% url 'logout' %}}" class="hover:text-yellow-300">Logout</a>
            </div>
        </div>
    </nav>

    <div class="flex">
        {admin_sidebar}

        <main class="flex-1 p-8">
            <div class="max-w-3xl">
                <h1 class="text-3xl font-bold text-gray-800 mb-8">{{% if object %}}Edit{{% else %}}Tambah{{% endif %}} Buku</h1>

                <div class="bg-white p-8 rounded-lg shadow-lg">
                    <form method="post" enctype="multipart/form-data" class="space-y-6">
                        {{% csrf_token %}}
                        {{% for field in form %}}
                            <div>
                                <label class="block text-gray-700 font-bold mb-2">{{{{ field.label }}}}</label>
                                {{{{ field }}}}
                                {{% if field.errors %}}
                                    {{% for error in field.errors %}}
                                        <p class="text-red-500 text-sm mt-1">{{{{ error }}}}</p>
                                    {{% endfor %}}
                                {{% endif %}}
                            </div>
                        {{% endfor %}}
                        <div class="flex space-x-4">
                            <button type="submit" class="bg-green-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-green-600 transition">
                                Simpan
                            </button>
                            <a href="{{% url 'buku_list_admin' %}}" class="bg-gray-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-gray-600 transition">
                                Batal
                            </a>
                        </div>
                    </form>
                </div>
            </div>
        </main>
    </div>
</div>
{{% endblock %}}''',

    'buku_confirm_delete.html': f'''{{% extends 'perpustakaan/base.html' %}}

{{% block title %}}Hapus Buku{{% endblock %}}

{{% block content %}}
<div class="min-h-screen bg-gray-100">
    <nav class="bg-green-600 text-white shadow-lg">
        <div class="container mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold">Perpustakaan - Admin</h1>
            <div class="space-x-4">
                <a href="{{% url 'admin_dashboard' %}}" class="hover:text-yellow-300">Dashboard</a>
                <a href="{{% url 'admin_profile' %}}" class="hover:text-yellow-300">Profile</a>
                <a href="{{% url 'logout' %}}" class="hover:text-yellow-300">Logout</a>
            </div>
        </div>
    </nav>

    <div class="flex">
        {admin_sidebar}

        <main class="flex-1 p-8">
            <div class="max-w-2xl">
                <h1 class="text-3xl font-bold text-gray-800 mb-8">Hapus Buku</h1>

                <div class="bg-white p-8 rounded-lg shadow-lg">
                    <p class="text-xl mb-6">Apakah Anda yakin ingin menghapus buku <strong>{{{{ object.judul }}}}</strong>?</p>
                    <form method="post">
                        {{% csrf_token %}}
                        <div class="flex space-x-4">
                            <button type="submit" class="bg-red-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-red-600 transition">
                                Ya, Hapus
                            </button>
                            <a href="{{% url 'buku_list_admin' %}}" class="bg-gray-500 text-white px-6 py-3 rounded-lg font-bold hover:bg-gray-600 transition">
                                Batal
                            </a>
                        </div>
                    </form>
                </div>
            </div>
        </main>
    </div>
</div>
{{% endblock %}}''',

    'peminjaman_list_admin.html': f'''{{% extends 'perpustakaan/base.html' %}}

{{% block title %}}Kelola Peminjaman{{% endblock %}}

{{% block content %}}
<div class="min-h-screen bg-gray-100">
    <nav class="bg-green-600 text-white shadow-lg">
        <div class="container mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold">Perpustakaan - Admin</h1>
            <div class="space-x-4">
                <a href="{{% url 'admin_dashboard' %}}" class="hover:text-yellow-300">Dashboard</a>
                <a href="{{% url 'admin_profile' %}}" class="hover:text-yellow-300">Profile</a>
                <a href="{{% url 'logout' %}}" class="hover:text-yellow-300">Logout</a>
            </div>
        </div>
    </nav>

    <div class="flex">
        {admin_sidebar}

        <main class="flex-1 p-8">
            <h1 class="text-3xl font-bold text-gray-800 mb-8">Kelola Peminjaman</h1>

            <!-- Filter -->
            <div class="bg-white p-6 rounded-lg shadow-lg mb-6">
                <form method="get" class="flex space-x-4">
                    <select name="status" class="px-4 py-2 border rounded-lg flex-1">
                        <option value="">Semua Status</option>
                        <option value="dipinjam" {{% if request.GET.status == 'dipinjam' %}}selected{{% endif %}}>Dipinjam</option>
                        <option value="dikembalikan" {{% if request.GET.status == 'dikembalikan' %}}selected{{% endif %}}>Dikembalikan</option>
                    </select>
                    <button type="submit" class="bg-green-500 text-white px-6 py-2 rounded-lg hover:bg-green-600">
                        Filter
                    </button>
                </form>
            </div>

            <div class="bg-white rounded-lg shadow-lg overflow-hidden">
                <table class="w-full">
                    <thead class="bg-gray-50">
                        <tr>
                            <th class="text-left py-4 px-6">ID</th>
                            <th class="text-left py-4 px-6">User</th>
                            <th class="text-left py-4 px-6">Buku</th>
                            <th class="text-left py-4 px-6">Tanggal Pinjam</th>
                            <th class="text-left py-4 px-6">Tanggal Kembali</th>
                            <th class="text-left py-4 px-6">Status</th>
                        </tr>
                    </thead>
                    <tbody>
                        {{% for peminjaman in peminjaman_list %}}
                        <tr class="border-b hover:bg-gray-50">
                            <td class="py-4 px-6">{{{{ peminjaman.id }}}}</td>
                            <td class="py-4 px-6">{{{{ peminjaman.user.username }}}}</td>
                            <td class="py-4 px-6">{{{{ peminjaman.buku.judul }}}}</td>
                            <td class="py-4 px-6">{{{{ peminjaman.tanggal_pinjam|date:"d M Y H:i" }}}}</td>
                            <td class="py-4 px-6">
                                {{% if peminjaman.tanggal_kembali %}}
                                    {{{{ peminjaman.tanggal_kembali|date:"d M Y H:i" }}}}
                                {{% else %}}
                                    -
                                {{% endif %}}
                            </td>
                            <td class="py-4 px-6">
                                <span class="px-3 py-1 rounded-full text-xs font-bold {{% if peminjaman.status == 'dipinjam' %}}bg-red-100 text-red-700{{% else %}}bg-green-100 text-green-700{{% endif %}}">
                                    {{{{ peminjaman.get_status_display }}}}
                                </span>
                            </td>
                        </tr>
                        {{% empty %}}
                        <tr>
                            <td colspan="6" class="text-center py-8 text-gray-500">Tidak ada peminjaman</td>
                        </tr>
                        {{% endfor %}}
                    </tbody>
                </table>
            </div>
        </main>
    </div>
</div>
{{% endblock %}}''',
}

# Create templates
base_path = 'perpustakaan/templates/perpustakaan'
os.makedirs(base_path, exist_ok=True)

for filename, content in templates.items():
    filepath = os.path.join(base_path, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Created: {filepath}')

print(f'\\n✅ Created {len(templates)} admin templates successfully!')
