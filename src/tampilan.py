# Modul 2: Fungsi Tampilan dan Utilitas Terminal

import os


def bersihkan_layar():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def jeda_kembali():
    print()
    input("  Tekan Enter untuk kembali ke menu...")


def potong_teks(teks, batas):
    if len(teks) > batas:
        return teks[:batas - 3] + "..."
    return teks


def format_rupiah(nominal):
    teks_angka = f"{nominal:,}"
    return "Rp" + teks_angka.replace(",", ".")


def buat_bar_persen(persen, panjang):
    terisi = int((persen / 100) * panjang)
    if terisi > panjang:
        terisi = panjang
    if terisi < 0:
        terisi = 0
    kosong = panjang - terisi
    return "[" + ("█" * terisi) + ("░" * kosong) + "]"


def tampilkan_header(judul, subjudul, lebar):
    dalam = lebar - 2
    print("╔" + ("═" * dalam) + "╗")
    print(f"║{judul:^{dalam}}║")
    if subjudul != "":
        print(f"║{subjudul:^{dalam}}║")
    print("╚" + ("═" * dalam) + "╝")


def tampilkan_tabel_buku(data_buku):
    garis_atas = "┌────┬────────┬───────────────────────────────┬────────────────────┬────────────────────┬────────────┬──────────────┐"
    garis_tengah = "├────┼────────┼───────────────────────────────┼────────────────────┼────────────────────┼────────────┼──────────────┤"
    garis_bawah = "└────┴────────┴───────────────────────────────┴────────────────────┴────────────────────┴────────────┴──────────────┘"

    print(garis_atas)
    print(
        f"│ {'No':^2} │ {'Kode':^6} │ {'Judul Buku':<29} │ {'Penulis':<18} │ "
        f"{'Kategori':<18} │ {'Status':^10} │ {'Peminjam':<12} │"
    )
    print(garis_tengah)

    for i in range(len(data_buku)):
        buku = data_buku[i]
        nomor = i + 1
        kode = potong_teks(buku[0], 6)
        judul = potong_teks(buku[1], 29)
        penulis = potong_teks(buku[2], 18)
        kategori = potong_teks(buku[3], 18)
        status_label = "[" + buku[4] + "]"
        peminjam = potong_teks(buku[5], 12)

        print(
            f"│ {nomor:>2} │ {kode:^6} │ {judul:<29} │ {penulis:<18} │ "
            f"{kategori:<18} │ {status_label:^10} │ {peminjam:<12} │"
        )

    print(garis_bawah)


def tampilkan_tabel_dipinjam(data_dipinjam):
    garis_atas = "┌────┬────────┬───────────────────────────────┬────────────────────┬────────────────┬──────────────┐"
    garis_tengah = "├────┼────────┼───────────────────────────────┼────────────────────┼────────────────┼──────────────┤"
    garis_bawah = "└────┴────────┴───────────────────────────────┴────────────────────┴────────────────┴──────────────┘"

    print(garis_atas)
    print(
        f"│ {'No':^2} │ {'Kode':^6} │ {'Judul Buku':<29} │ {'Kategori':<18} │ "
        f"{'Peminjam':<14} │ {'Batas Pinjam':^12} │"
    )
    print(garis_tengah)

    for i in range(len(data_dipinjam)):
        buku = data_dipinjam[i]
        nomor = i + 1
        kode = potong_teks(buku[0], 6)
        judul = potong_teks(buku[1], 29)
        kategori = potong_teks(buku[3], 18)
        peminjam = potong_teks(buku[5], 14)
        durasi_teks = f"{buku[6]} hari"

        print(
            f"│ {nomor:>2} │ {kode:^6} │ {judul:<29} │ {kategori:<18} │ "
            f"{peminjam:<14} │ {durasi_teks:^12} │"
        )

    print(garis_bawah)


def hitung_jumlah_status(data_buku, status_dicari):
    jumlah = 0
    for i in range(len(data_buku)):
        if data_buku[i][4] == status_dicari:
            jumlah = jumlah + 1
    return jumlah
