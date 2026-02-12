from django.contrib import admin
from .models import Tema, Buku, Peminjaman


@admin.register(Tema)
class TemaAdmin(admin.ModelAdmin):
    list_display = ['id', 'nama_tema']
    search_fields = ['nama_tema']


@admin.register(Buku)
class BukuAdmin(admin.ModelAdmin):
    list_display = ['id', 'judul', 'penulis', 'tema', 'status', 'tanggal_dibuat']
    list_filter = ['status', 'tema', 'tanggal_dibuat']
    search_fields = ['judul', 'penulis']
    list_editable = ['status']


@admin.register(Peminjaman)
class PeminjamanAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'buku', 'tanggal_pinjam', 'tanggal_kembali', 'status']
    list_filter = ['status', 'tanggal_pinjam']
    search_fields = ['user__username', 'buku__judul']
    list_editable = ['status']
