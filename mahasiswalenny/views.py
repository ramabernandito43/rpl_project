from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Mahasiswa


def index(request):
    context = {
        'judul': 'Halo Mahasiswa',
        'deskripsi': 'Contoh halaman index menggunakan Django templates dan static files.'
    }
    return render(request, 'mahasiswalenny/index.html', context)


# ---------- READ ----------
@login_required(login_url='/accounts/login/')
def daftar(request):
    mahasiswa = Mahasiswa.objects.all()
    return render(
        request,
        'mahasiswalenny/daftar.html',
        {'mahasiswa': mahasiswa}
    )


# ---------- Validasi (Latihan 1: semua field wajib diisi) ----------
def validasi(data, id_sendiri=None):
    nim = data.get('nim', '').strip()
    nama = data.get('nama', '').strip()
    programstudi = data.get('programstudi', '').strip()
    angkatan = data.get('angkatan', '').strip()

    errors = []
    if not nim:
        errors.append('NIM wajib diisi.')
    elif len(nim) > 15:
        errors.append('NIM maksimal 15 karakter.')
    elif Mahasiswa.objects.filter(nim=nim).exclude(id=id_sendiri).exists():
        errors.append('NIM sudah terdaftar.')

    if not nama:
        errors.append('Nama wajib diisi.')
    elif len(nama) > 100:
        errors.append('Nama maksimal 100 karakter.')

    if not programstudi:
        errors.append('Program Studi wajib diisi.')
    elif len(programstudi) > 50:
        errors.append('Program Studi maksimal 50 karakter.')

    if not angkatan:
        errors.append('Angkatan wajib diisi.')
    elif not angkatan.isdigit():
        errors.append('Angkatan harus berupa angka.')

    bersih = {
        'nim': nim,
        'nama': nama,
        'programstudi': programstudi,
        'angkatan': angkatan,
    }
    return bersih, errors


# ---------- CREATE ----------
@login_required(login_url='/accounts/login/')
def tambah_mahasiswa(request):
    data = {'nim': '', 'nama': '', 'programstudi': '', 'angkatan': ''}
    errors = []
    if request.method == 'POST':
        data, errors = validasi(request.POST)
        if not errors:
            Mahasiswa.objects.create(
                nim=data['nim'],
                nama=data['nama'],
                programstudi=data['programstudi'],
                angkatan=int(data['angkatan'])
            )
            return redirect('daftar')
    return render(request, 'mahasiswalenny/tambah.html',
                  {'data': data, 'errors': errors})


# ---------- UPDATE ----------
@login_required(login_url='/accounts/login/')
def edit_mahasiswa(request, id):
    mhs = get_object_or_404(Mahasiswa, id=id)
    data = {
        'nim': mhs.nim,
        'nama': mhs.nama,
        'programstudi': mhs.programstudi,
        'angkatan': mhs.angkatan if mhs.angkatan is not None else '',
    }
    errors = []
    if request.method == 'POST':
        data, errors = validasi(request.POST, id_sendiri=mhs.id)
        if not errors:
            mhs.nim = data['nim']
            mhs.nama = data['nama']
            mhs.programstudi = data['programstudi']
            mhs.angkatan = int(data['angkatan'])
            mhs.save()
            return redirect('daftar')
    return render(request, 'mahasiswalenny/edit.html',
                  {'mhs': mhs, 'data': data, 'errors': errors})


# ---------- DELETE ----------
@login_required(login_url='/accounts/login/')
def hapus_mahasiswa(request, id):
    mhs = get_object_or_404(Mahasiswa, id=id)
    mhs.delete()
    return redirect('daftar')
