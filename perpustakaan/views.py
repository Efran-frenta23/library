from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.db.models import Q, Count
from django.utils import timezone
from .models import Tema, Buku, Peminjaman
from .forms import AdminLoginForm, PengunjungLoginForm, TemaForm, BukuForm, UserProfileForm, RegisterForm
from .decorators import admin_required, pengunjung_required


# ==================== AUTH VIEWS ====================

def login_admin_view(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin_dashboard')

    if request.method == 'POST':
        form = AdminLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                if user.is_staff:
                    login(request, user)
                    messages.success(request, f'Selamat datang, {user.username}!')
                    return redirect('admin_dashboard')
                else:
                    messages.error(request, 'Anda bukan admin! Silakan login sebagai pengunjung.')
            else:
                messages.error(request, 'Username atau password salah!')
    else:
        form = AdminLoginForm()
    return render(request, 'perpustakaan/login_admin.html', {'form': form})


def login_pengunjung_view(request):
    if request.user.is_authenticated and not request.user.is_staff:
        return redirect('dashboard')

    if request.method == 'POST':
        form = PengunjungLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                if not user.is_staff:
                    login(request, user)
                    messages.success(request, f'Selamat datang, {user.username}!')
                    return redirect('dashboard')
                else:
                    messages.error(request, 'Anda adalah admin! Silakan login di halaman admin.')
            else:
                messages.error(request, 'Username atau password salah!')
    else:
        form = PengunjungLoginForm()
    return render(request, 'perpustakaan/login_pengunjung.html', {'form': form})


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registrasi berhasil! Silakan login.')
            return redirect('login_pengunjung')
    else:
        form = RegisterForm()
    return render(request, 'perpustakaan/register.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, 'Anda telah logout.')
    return redirect('login_pengunjung')


# ==================== ADMIN VIEWS ====================

@admin_required
def admin_dashboard_view(request):
    total_buku = Buku.objects.count()
    buku_tersedia = Buku.objects.filter(status=True).count()
    buku_dipinjam = Buku.objects.filter(status=False).count()
    total_peminjaman = Peminjaman.objects.count()
    peminjaman_aktif = Peminjaman.objects.filter(status='dipinjam').count()

    recent_peminjaman = Peminjaman.objects.select_related('user', 'buku').order_by('-tanggal_pinjam')[:5]

    context = {
        'total_buku': total_buku,
        'buku_tersedia': buku_tersedia,
        'buku_dipinjam': buku_dipinjam,
        'total_peminjaman': total_peminjaman,
        'peminjaman_aktif': peminjaman_aktif,
        'recent_peminjaman': recent_peminjaman,
    }
    return render(request, 'perpustakaan/admin_dashboard.html', context)


@admin_required
def admin_profile_view(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile berhasil diupdate!')
            return redirect('admin_profile')
    else:
        form = UserProfileForm(instance=request.user)

    buku_ditambahkan = Buku.objects.filter(created_by=request.user).count()
    peminjaman_aktif = Peminjaman.objects.filter(status='dipinjam').count()

    context = {
        'form': form,
        'buku_ditambahkan': buku_ditambahkan,
        'peminjaman_aktif': peminjaman_aktif,
    }
    return render(request, 'perpustakaan/admin_profile.html', context)


# ==================== TEMA CRUD (Admin Only) ====================

@method_decorator(admin_required, name='dispatch')
class TemaListView(ListView):
    model = Tema
    template_name = 'perpustakaan/tema_list.html'
    context_object_name = 'tema_list'
    paginate_by = 10


@method_decorator(admin_required, name='dispatch')
class TemaCreateView(CreateView):
    model = Tema
    form_class = TemaForm
    template_name = 'perpustakaan/tema_form.html'
    success_url = reverse_lazy('tema_list')

    def form_valid(self, form):
        messages.success(self.request, 'Tema berhasil ditambahkan!')
        return super().form_valid(form)


@method_decorator(admin_required, name='dispatch')
class TemaUpdateView(UpdateView):
    model = Tema
    form_class = TemaForm
    template_name = 'perpustakaan/tema_form.html'
    success_url = reverse_lazy('tema_list')

    def form_valid(self, form):
        messages.success(self.request, 'Tema berhasil diupdate!')
        return super().form_valid(form)


@method_decorator(admin_required, name='dispatch')
class TemaDeleteView(DeleteView):
    model = Tema
    template_name = 'perpustakaan/tema_confirm_delete.html'
    success_url = reverse_lazy('tema_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Tema berhasil dihapus!')
        return super().delete(request, *args, **kwargs)


# ==================== BUKU CRUD (Admin Only) ====================

@method_decorator(admin_required, name='dispatch')
class BukuListAdminView(ListView):
    model = Buku
    template_name = 'perpustakaan/buku_list_admin.html'
    context_object_name = 'buku_list'
    paginate_by = 12

    def get_queryset(self):
        queryset = Buku.objects.select_related('tema', 'created_by').all()
        search = self.request.GET.get('search')
        tema_id = self.request.GET.get('tema')

        if search:
            queryset = queryset.filter(
                Q(judul__icontains=search) |
                Q(penulis__icontains=search)
            )
        if tema_id:
            queryset = queryset.filter(tema_id=tema_id)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tema_list'] = Tema.objects.all()
        return context


@method_decorator(admin_required, name='dispatch')
class BukuCreateView(CreateView):
    model = Buku
    form_class = BukuForm
    template_name = 'perpustakaan/buku_form.html'
    success_url = reverse_lazy('buku_list_admin')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        messages.success(self.request, 'Buku berhasil ditambahkan!')
        return super().form_valid(form)


@method_decorator(admin_required, name='dispatch')
class BukuUpdateView(UpdateView):
    model = Buku
    form_class = BukuForm
    template_name = 'perpustakaan/buku_form.html'
    success_url = reverse_lazy('buku_list_admin')

    def form_valid(self, form):
        messages.success(self.request, 'Buku berhasil diupdate!')
        return super().form_valid(form)


@method_decorator(admin_required, name='dispatch')
class BukuDeleteView(DeleteView):
    model = Buku
    template_name = 'perpustakaan/buku_confirm_delete.html'
    success_url = reverse_lazy('buku_list_admin')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Buku berhasil dihapus!')
        return super().delete(request, *args, **kwargs)


# ==================== PEMINJAMAN ADMIN VIEWS ====================

@method_decorator(admin_required, name='dispatch')
class PeminjamanListAdminView(ListView):
    model = Peminjaman
    template_name = 'perpustakaan/peminjaman_list_admin.html'
    context_object_name = 'peminjaman_list'
    paginate_by = 20

    def get_queryset(self):
        queryset = Peminjaman.objects.select_related('user', 'buku').all()
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        return queryset


@admin_required
def toggle_buku_status(request, pk):
    buku = get_object_or_404(Buku, pk=pk)
    buku.status = not buku.status
    buku.save()
    messages.success(request, f'Status buku "{buku.judul}" berhasil diubah!')
    return redirect('buku_list_admin')


# ==================== PENGUNJUNG VIEWS ====================

@pengunjung_required
def dashboard_view(request):
    buku_list = Buku.objects.select_related('tema').filter(status=True)[:8]
    peminjaman_aktif = Peminjaman.objects.filter(
        user=request.user,
        status='dipinjam'
    ).select_related('buku').count()

    context = {
        'buku_list': buku_list,
        'peminjaman_aktif': peminjaman_aktif,
    }
    return render(request, 'perpustakaan/dashboard.html', context)


@pengunjung_required
def profile_view(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile berhasil diupdate!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user)

    peminjaman_aktif = Peminjaman.objects.filter(
        user=request.user,
        status='dipinjam'
    ).select_related('buku')

    riwayat_peminjaman = Peminjaman.objects.filter(
        user=request.user,
        status='dikembalikan'
    ).select_related('buku').order_by('-tanggal_kembali')[:10]

    context = {
        'form': form,
        'peminjaman_aktif': peminjaman_aktif,
        'riwayat_peminjaman': riwayat_peminjaman,
    }
    return render(request, 'perpustakaan/profile.html', context)


@method_decorator(pengunjung_required, name='dispatch')
class BukuListView(ListView):
    model = Buku
    template_name = 'perpustakaan/buku_list.html'
    context_object_name = 'buku_list'
    paginate_by = 12

    def get_queryset(self):
        queryset = Buku.objects.select_related('tema').all()
        search = self.request.GET.get('search')
        tema_id = self.request.GET.get('tema')

        if search:
            queryset = queryset.filter(
                Q(judul__icontains=search) |
                Q(penulis__icontains=search)
            )
        if tema_id:
            queryset = queryset.filter(tema_id=tema_id)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tema_list'] = Tema.objects.all()
        return context


@method_decorator(pengunjung_required, name='dispatch')
class BukuDetailView(DetailView):
    model = Buku
    template_name = 'perpustakaan/buku_detail.html'
    context_object_name = 'buku'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Check if user already borrowed this book
        context['sudah_dipinjam'] = Peminjaman.objects.filter(
            user=self.request.user,
            buku=self.object,
            status='dipinjam'
        ).exists()
        return context


@pengunjung_required
def pinjam_buku_view(request, pk):
    buku = get_object_or_404(Buku, pk=pk)

    # Validasi: cek apakah buku tersedia
    if not buku.status:
        messages.error(request, 'Buku ini sedang dipinjam!')
        return redirect('buku_detail', pk=pk)

    # Validasi: cek apakah user sudah meminjam buku ini
    sudah_dipinjam = Peminjaman.objects.filter(
        user=request.user,
        buku=buku,
        status='dipinjam'
    ).exists()

    if sudah_dipinjam:
        messages.error(request, 'Anda sudah meminjam buku ini!')
        return redirect('buku_detail', pk=pk)

    # Buat peminjaman baru
    Peminjaman.objects.create(
        user=request.user,
        buku=buku,
        status='dipinjam'
    )

    # Update status buku
    buku.status = False
    buku.save()

    messages.success(request, f'Buku "{buku.judul}" berhasil dipinjam!')
    return redirect('profile')


@pengunjung_required
def kembalikan_buku_view(request, pk):
    peminjaman = get_object_or_404(
        Peminjaman,
        pk=pk,
        user=request.user,
        status='dipinjam'
    )

    # Update peminjaman
    peminjaman.status = 'dikembalikan'
    peminjaman.tanggal_kembali = timezone.now()
    peminjaman.save()

    # Update status buku
    buku = peminjaman.buku
    buku.status = True
    buku.save()

    messages.success(request, f'Buku "{buku.judul}" berhasil dikembalikan!')
    return redirect('profile')


# ==================== HOME VIEW ====================

def home_view(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        else:
            return redirect('dashboard')
    return render(request, 'perpustakaan/home.html')
