Nama: ANDREAN SATRIA BAGASKARA
NRP:251-111-012
Mata kuliah: Praktikum Algoritma Dan Pemrograman I
Prodi: Informatika
Kampus: Universitas Bhinneka Nusantara

# Mesin ATM Sederhana (CLI)
Program ini merupakan aplikasi Mesin ATM sederhana berbasis Command Line Interface (CLI)
yang dibuat menggunakan bahasa pemrograman Python. Program ini dibuat untuk memenuhi responsi 2 mata kuliah Praktikum Algoritma dan Pemrograman I.

Program ini menggabungkan seluruh materi yang telah dipelajari, seperti variabel, percabangan, perulangan, fungsi, List, dan Dictionary ke dalam satu program yang utuh dan berjalan secara interaktif.

## Tujuan Program
- Mengintegrasikan seluruh materi pemrograman dasar dalam satu aplikasi
- Membuat program CLI yang interaktif dan modular
- Menerapkan konsep CRUD (Create, Read, Update, Delete)
- Melatih validasi input agar program tidak error

## Fitur Program
Program ATM ini memiliki fitur-fitur berikut:
- Login menggunakan PIN
- Cek saldo
- Tarik tunai dengan validasi saldo dan batas penarikan
- Setor tunai
- Ganti PIN
- Melihat riwayat transaksi
- Menghapus riwayat transaksi
- Transfer saldo (simulasi)
- Melihat ringkasan transaksi

## Keunggulan Program
- Program menggunakan validasi input berlapis sehingga tidak mengalami error walaupun pengguna memasukkan input yang tidak sesuai.
- Program berjalan stabil dan tidak mengalami crash.
- Setiap fitur dibuat dalam fungsi terpisah sehingga kode rapi dan mudah dipahami.
- Program berjalan terus menggunakan menu (infinite loop) sampai user memilih keluar.
- Fitur tambahan dibuat tanpa melanggar ketentuan responsi 2.

## Struktur Data
Program ini menggunakan struktur data Dictionary dan List sebagai penyimpanan data
sementara selama program berjalan.

Contoh struktur data yang digunakan:
{
  "PIN": "1234",
  "Saldo": 500000,
  "Riwayat": []
}

## Penerapan CRUD dalam Program
- Create : Menambahkan data transaksi (setor, tarik, transfer) ke riwayat
- Read   : Menampilkan saldo, riwayat transaksi, dan ringkasan transaksi
- Update : Mengubah saldo dan PIN akun
- Delete : Menghapus seluruh riwayat transaksi

## Cara Menjalankan Program
1. Pastikan Python sudah terinstall di komputer
2. Buka folder program menggunakan Visual Studio Code
3. Jalankan program melalui terminal dengan perintah: python atm_cli.py

## Catatan
- Program ini tidak menggunakan database dan library tambahan
- Data hanya tersimpan selama program berjalan
- Program dibuat sesuai dengan ketentuan responsi 2 Praktikum Algoritma dan Pemrograman I
