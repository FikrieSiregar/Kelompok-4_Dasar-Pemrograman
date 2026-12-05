# Modul 6: Program Utama (Jalankan file ini untuk memulai aplikasi)
# Commit: Muhammad Fikrie Akbar Siregar
from data import daftar_buku, daftar_kutipan, riwayat_peminjaman
from tampilan import (
    bersihkan_layar,
    hitung_jumlah_status,
    jeda_kembali,
    tampilkan_header
)
from fitur_katalog import cari_buku, lihat_daftar_buku, tambah_buku_baru
from fitur_transaksi import kembalikan_buku, pinjam_buku
from fitur_laporan import tampilkan_penutup, tampilkan_statistik


def jalankan_program():
    berjalan = True

    while berjalan:
        bersihkan_layar()
        total_koleksi = len(daftar_buku)
        tersedia = hitung_jumlah_status(daftar_buku, "TERSEDIA")
        dipinjam = hitung_jumlah_status(daftar_buku, "DIPINJAM")
        total_peminjaman = len(riwayat_peminjaman)

        tampilkan_header(
            "SISTEM PEMINJAMAN & PENGEMBALIAN BUKU PERPUSTAKAAN",
            "Mendukung SDGs 4 (Quality Education / Pendidikan Berkualitas)",
            82
        )
        print()
        print(f"  \"{daftar_kutipan[0]}\"")
        print()
        print(
            f"  Status Koleksi : {total_koleksi} Buku | Tersedia: {tersedia} | "
            f"Dipinjam: {dipinjam} | Total Peminjaman: {total_peminjaman}"
        )
        print("  ┌────────────────────────────────────────────────────────────────────────────┐")
        print(f"  │ {'MENU UTAMA PERPUSTAKAAN':^74} │")
        print("  ├────────────────────────────────────────────────────────────────────────────┤")
        print(f"  │  {'[1] Lihat Daftar Buku':<73} │")
        print(f"  │  {'[2] Cari Buku (Judul / Kode / Kategori)':<73} │")
        print(f"  │  {'[3] Pinjam Buku':<73} │")
        print(f"  │  {'[4] Kembalikan Buku (Cek Ketepatan Waktu & Denda)':<73} │")
        print(f"  │  {'[5] Tambah Buku Edukasi Baru (Donasi Buku)':<73} │")
        print(f"  │  {'[6] Statistik Literasi SDGs 4':<73} │")
        print(f"  │  {'[7] Keluar Program':<73} │")
        print("  └────────────────────────────────────────────────────────────────────────────┘")
        print()

        pilihan = input("  Pilih menu (1-7) : ").strip()

        if pilihan == "1":
            lihat_daftar_buku(daftar_buku)
        elif pilihan == "2":
            cari_buku(daftar_buku)
        elif pilihan == "3":
            pinjam_buku(daftar_buku, riwayat_peminjaman)
        elif pilihan == "4":
            kembalikan_buku(daftar_buku, riwayat_peminjaman)
        elif pilihan == "5":
            tambah_buku_baru(daftar_buku)
        elif pilihan == "6":
            tampilkan_statistik(daftar_buku, riwayat_peminjaman)
        elif pilihan == "7":
            tampilkan_penutup(daftar_buku, riwayat_peminjaman)
            berjalan = False
        else:
            print()
            print("  [!] Pilihan tidak valid. Silakan masukkan angka 1 sampai 7.")
            jeda_kembali()


jalankan_program()
