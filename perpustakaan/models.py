from django.db import models
from django.contrib.auth.models import User


class Tema(models.Model):
    nama_tema = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = 'Tema'
        verbose_name_plural = 'Tema'
        ordering = ['nama_tema']

    def __str__(self):
        return self.nama_tema


class Buku(models.Model):
    judul = models.CharField(max_length=200)
    penulis = models.CharField(max_length=200)
    deskripsi = models.TextField()
    tema = models.ForeignKey(Tema, on_delete=models.CASCADE, related_name='buku')
    gambar = models.ImageField(upload_to='buku/', null=True, blank=True)
    status = models.BooleanField(default=True, help_text='True = Tersedia, False = Dipinjam')
    tanggal_dibuat = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='buku_dibuat')

    class Meta:
        verbose_name = 'Buku'
        verbose_name_plural = 'Buku'
        ordering = ['-tanggal_dibuat']

    def __str__(self):
        return self.judul

    @property
    def status_display(self):
        return 'Tersedia' if self.status else 'Dipinjam'


class Peminjaman(models.Model):
    STATUS_CHOICES = [
        ('dipinjam', 'Dipinjam'),
        ('dikembalikan', 'Dikembalikan'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='peminjaman')
    buku = models.ForeignKey(Buku, on_delete=models.CASCADE, related_name='peminjaman')
    tanggal_pinjam = models.DateTimeField(auto_now_add=True)
    tanggal_kembali = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='dipinjam')

    class Meta:
        verbose_name = 'Peminjaman'
        verbose_name_plural = 'Peminjaman'
        ordering = ['-tanggal_pinjam']

    def __str__(self):
        return f'{self.user.username} - {self.buku.judul}'
