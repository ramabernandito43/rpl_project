from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def login_view(request):
    # Kalau sudah login, langsung ke halaman daftar mahasiswa
    if request.user.is_authenticated:
        return redirect('daftar')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('daftar')
        else:
            messages.error(request, 'Username atau password salah!')
    return render(request, 'accounts/login.html')


@login_required(login_url='/accounts/login/')
def logout_view(request):
    auth_logout(request)
    messages.success(request, 'Anda berhasil logout.')
    return redirect('login')
