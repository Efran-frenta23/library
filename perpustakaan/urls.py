from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home_view, name='home'),

    # Auth
    path('login-admin/', views.login_admin_view, name='login_admin'),
    path('login-pengunjung/', views.login_pengunjung_view, name='login_pengunjung'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    # Admin
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('admin-profile/', views.admin_profile_view, name='admin_profile'),

    # Tema CRUD (Admin)
    path('admin/tema/', views.TemaListView.as_view(), name='tema_list'),
    path('admin/tema/tambah/', views.TemaCreateView.as_view(), name='tema_create'),
    path('admin/tema/<int:pk>/edit/', views.TemaUpdateView.as_view(), name='tema_update'),
    path('admin/tema/<int:pk>/hapus/', views.TemaDeleteView.as_view(), name='tema_delete'),

    # Buku CRUD (Admin)
    path('admin/buku/', views.BukuListAdminView.as_view(), name='buku_list_admin'),
    path('admin/buku/tambah/', views.BukuCreateView.as_view(), name='buku_create'),
    path('admin/buku/<int:pk>/edit/', views.BukuUpdateView.as_view(), name='buku_update'),
    path('admin/buku/<int:pk>/hapus/', views.BukuDeleteView.as_view(), name='buku_delete'),
    path('admin/buku/<int:pk>/toggle-status/', views.toggle_buku_status, name='toggle_buku_status'),

    # Peminjaman (Admin)
    path('admin/peminjaman/', views.PeminjamanListAdminView.as_view(), name='peminjaman_list_admin'),

    # Pengunjung
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('profile/', views.profile_view, name='profile'),
    path('buku/', views.BukuListView.as_view(), name='buku_list'),
    path('buku/<int:pk>/', views.BukuDetailView.as_view(), name='buku_detail'),
    path('buku/<int:pk>/pinjam/', views.pinjam_buku_view, name='pinjam_buku'),
    path('peminjaman/<int:pk>/kembalikan/', views.kembalikan_buku_view, name='kembalikan_buku'),
]
