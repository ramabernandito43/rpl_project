console.log('Halo dari main.js');

// Tugas Pertemuan 2: tampilkan alert saat tombol "Mulai" diklik.
// Setelah alert ditutup, link tetap lanjut ke halaman daftar (Pertemuan 4).
var tombol = document.getElementById('btn-mulai');
if (tombol) {
    tombol.addEventListener('click', function () {
        alert('Selamat belajar!');
    });
}
