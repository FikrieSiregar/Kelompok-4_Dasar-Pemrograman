# 📚 Sistem Peminjaman & Pengembalian Buku Perpustakaan (SDGs 4)

> Proyek Mata Kuliah **Dasar Pemrograman** — Kelompok 4 (KOM B2'26)  
> D-3 Teknik Informatika · Fakultas Vokasi · Universitas Sumatera Utara · 2026

## Tentang Proyek

Proyek ini adalah aplikasi perpustakaan berbasis terminal (**CLI**) menggunakan **Python** yang kami kerjakan sesuai arahan tugas dari **asisten laboratorium** mata kuliah Dasar Pemrograman. Program ini membantu pencatatan peminjaman dan pengembalian buku secara lebih rapi, sekaligus mendukung **SDGs 4 (*Quality Education*)** lewat peminjaman gratis (Rp0), donasi buku baru, perhitungan denda otomatis Rp1.000/hari, dan statistik literasi.

## Fitur Utama

| Menu | Fitur | Ringkasan |
|:----:|-------|-----------|
| 1 | Lihat Daftar Buku | Menampilkan tabel 15 buku awal beserta status (`TERSEDIA` / `DIPINJAM`) |
| 2 | Cari Buku | Pencarian berdasarkan kode, judul, atau kategori (tidak membedakan huruf besar/kecil) |
| 3 | Pinjam Buku | Peminjaman gratis 1–7 hari, validasi input, dan cetak bukti transaksi `TRX-xxx` |
| 4 | Kembalikan Buku | Cek ketepatan waktu dan hitung denda otomatis Rp1.000/hari jika terlambat |
| 5 | Tambah Buku Baru | Donasi buku edukasi baru dengan validasi kode unik (3–6 karakter) dan kategori |
| 6 | Statistik SDGs 4 | Progress bar ketersediaan buku, total denda, sebaran kategori, dan 5 riwayat terbaru |
| 7 | Keluar Program | Menampilkan ringkasan sesi dan kutipan literasi penutup |

## Alur Program (Flowchart)

```mermaid
flowchart LR
    A(["Mulai"]) --> B["Muat Data Awal"]
    B --> C{"Pilih Menu 1-7"}
    C -->|1, 2, 5| D["Katalog & Donasi"]
    C -->|3| E["Pinjam Gratis (1-7 Hari)"]
    C -->|4| F["Kembalikan & Cek Denda"]
    C -->|6| G["Statistik SDGs 4"]
    C -->|7| H(["Keluar"])
    D & E & F & G --> C
```

> **Perhitungan Denda:** `selisih = hari_aktual - durasi_rencana`. Jika `selisih > 0`, denda = `selisih × Rp1.000`. Jika tepat waktu atau lebih cepat (`selisih <= 0`), denda **Rp0**.

## Struktur Modul (`src/`)

Program dipecah menjadi **6 modul Python** menggunakan *nested list*, percabangan, perulangan, validasi input, dan hanya memakai pustaka bawaan `os`:

| File | Fungsi |
|------|--------|
| `src/data.py` | Data awal (15 buku, 3 riwayat, 7 kategori, 4 kutipan) dan konstanta aturan pinjam |
| `src/tampilan.py` | Fungsi bantu tampilan terminal (header, tabel, format Rupiah, progress bar) |
| `src/fitur_katalog.py` | Menu 1 (daftar buku), Menu 2 (cari buku), dan Menu 5 (tambah/donasi buku) |
| `src/fitur_transaksi.py` | Menu 3 (peminjaman + bukti `TRX-xxx`) dan Menu 4 (pengembalian + denda) |
| `src/fitur_laporan.py` | Menu 6 (statistik literasi SDGs 4) dan Menu 7 (layar penutup) |
| `src/main.py` | Program utama untuk menjalankan loop Menu 1–7 |

## Cara Menjalankan

Pastikan **Python 3** sudah terpasang, lalu jalankan perintah berikut di terminal:

```bash
cd src
python main.py
```

> **Catatan:** Lebarkan jendela terminal agar tabel 117 karakter tampil lurus. Data masih disimpan sementara di memori (*list*), sehingga kembali ke kondisi awal saat program ditutup.

<details>
<summary><b>Contoh Tampilan Menu Utama (klik untuk membuka)</b></summary>

```text
╔════════════════════════════════════════════════════════════════════════════════╗
║               SISTEM PEMINJAMAN & PENGEMBALIAN BUKU PERPUSTAKAAN               ║
║         Mendukung SDGs 4 (Quality Education / Pendidikan Berkualitas)          ║
╚════════════════════════════════════════════════════════════════════════════════╝

  Status Koleksi : 15 Buku | Tersedia: 12 | Dipinjam: 3 | Total Peminjaman: 3
  ┌────────────────────────────────────────────────────────────────────────────┐
  │                          MENU UTAMA PERPUSTAKAAN                           │
  ├────────────────────────────────────────────────────────────────────────────┤
  │  [1] Lihat Daftar Buku                                                     │
  │  [2] Cari Buku (Judul / Kode / Kategori)                                   │
  │  [3] Pinjam Buku                                                           │
  │  [4] Kembalikan Buku (Cek Ketepatan Waktu & Denda)                         │
  │  [5] Tambah Buku Edukasi Baru (Donasi Buku)                                │
  │  [6] Statistik Literasi SDGs 4                                             │
  │  [7] Keluar Program                                                        │
  └────────────────────────────────────────────────────────────────────────────┘
```

</details>

## Tim Penyusun — Kelompok 4 (KOM B2'26)

| Nama | NIM |
|------|:---:|
| Hesekiel Sihite | 261712083 |
| Muhammad Fikrie Akbar Siregar | 261712078 |
| Hanna Lashriya Pardosi | 261712080 |
| Siti Keisya Kamila | 261712075 |
| Zefanya Jordan Ginting | 261712077 |
| Albany Irzaqi Manaf | 261712087 |

**Dosen Pengampu:** Ade Maulana, S.Kom., M.T.I. · **Asisten Laboratorium:** Geraldo Stevansius Sitorus
