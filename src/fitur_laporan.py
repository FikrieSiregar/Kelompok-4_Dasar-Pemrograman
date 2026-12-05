# Modul 5: Fitur Statistik Literasi SDGs 4 dan Layar Penutup

from data import daftar_kutipan
from tampilan import (
    bersihkan_layar,
    buat_bar_persen,
    format_rupiah,
    hitung_jumlah_status,
    jeda_kembali,
    potong_teks,
    tampilkan_header
)


def tampilkan_statistik(data_buku, data_riwayat):
    # Menampilkan statistik koleksi, peminjaman, dan pengembalian buku perpustakaan.
    bersihkan_layar()
    tampilkan_header(
        "STATISTIK LITERASI & DAMPAK SDGs 4",
        "Ringkasan Koleksi, Tingkat Ketersediaan, dan Aktivitas Membaca",
        82
    )
    print()

    total_koleksi = len(data_buku)
    jumlah_tersedia = hitung_jumlah_status(data_buku, "TERSEDIA")
    jumlah_dipinjam = hitung_jumlah_status(data_buku, "DIPINJAM")
    total_peminjaman = len(data_riwayat)

    # Hitung pengembalian selesai dan total denda dari riwayat
    jumlah_selesai = 0
    total_denda = 0
    for i in range(len(data_riwayat)):
        if data_riwayat[i][5] != "Sedang Dipinjam":
            jumlah_selesai = jumlah_selesai + 1
        total_denda = total_denda + data_riwayat[i][6]

    if total_koleksi > 0:
        persen_tersedia = (jumlah_tersedia / total_koleksi) * 100
        persen_dibaca = (jumlah_dipinjam / total_koleksi) * 100
    else:
        persen_tersedia = 0.0
        persen_dibaca = 0.0

    bar_tersedia = buat_bar_persen(persen_tersedia, 20)
    bar_dibaca = buat_bar_persen(persen_dibaca, 20)

    print("  ┌────────────────────────────────────────────────────────────────────────────┐")
    print(f"  │ {'RINGKASAN LITERASI PERPUSTAKAAN':^74} │")
    print("  ├────────────────────────────────────────────────────────────────────────────┤")
    print(f"  │ {'Total Koleksi Buku':<26}: {f'{total_koleksi} buku':<46} │")
    print(f"  │ {'Buku Tersedia di Rak':<26}: {f'{jumlah_tersedia:>2} buku  {bar_tersedia} {persen_tersedia:5.1f}%':<46} │")
    print(f"  │ {'Buku Sedang Dibaca':<26}: {f'{jumlah_dipinjam:>2} buku  {bar_dibaca} {persen_dibaca:5.1f}%':<46} │")
    print(f"  │ {'Total Peminjaman Tercatat':<26}: {f'{total_peminjaman} transaksi ({jumlah_selesai} sudah dikembalikan)':<46} │")
    print(f"  │ {'Total Denda Terkumpul':<26}: {format_rupiah(total_denda):<46} │")
    print("  └────────────────────────────────────────────────────────────────────────────┘")

    # Hitung sebaran koleksi berdasarkan kategori tanpa dictionary
    daftar_kat = []
    for i in range(len(data_buku)):
        kat = data_buku[i][3]
        if kat not in daftar_kat:
            daftar_kat.append(kat)

    print()
    print("  Sebaran Koleksi Berdasarkan Kategori Edukasi:")
    print("  ┌──────────────────────────┬──────────┬──────────┬──────────┐")
    print(f"  │ {'Kategori Edukasi':<24} │ {'Total':^8} │ {'Tersedia':^8} │ {'Dipinjam':^8} │")
    print("  ├──────────────────────────┼──────────┼──────────┼──────────┤")

    for i in range(len(daftar_kat)):
        nama_kat = daftar_kat[i]
        kat_total = 0
        kat_tersedia = 0
        kat_dipinjam = 0

        for j in range(len(data_buku)):
            if data_buku[j][3] == nama_kat:
                kat_total = kat_total + 1
                if data_buku[j][4] == "TERSEDIA":
                    kat_tersedia = kat_tersedia + 1
                else:
                    kat_dipinjam = kat_dipinjam + 1

        print(f"  │ {potong_teks(nama_kat, 24):<24} │ {kat_total:^8} │ {kat_tersedia:^8} │ {kat_dipinjam:^8} │")

    print("  └──────────────────────────┴──────────┴──────────┴──────────┘")

    # Tampilkan maksimal 5 riwayat peminjaman terakhir
    if len(data_riwayat) > 0:
        print()
        print("  Riwayat Peminjaman Terbaru:")
        print("  ┌────────┬─────────────────────────┬──────────────┬──────────────────┬──────────┐")
        print(f"  │ {'Kode':^6} │ {'Judul Buku':<23} │ {'Peminjam':<12} │ {'Status':<16} │ {'Denda':>8} │")
        print("  ├────────┼─────────────────────────┼──────────────┼──────────────────┼──────────┤")

        mulai = len(data_riwayat) - 5
        if mulai < 0:
            mulai = 0

        for i in range(len(data_riwayat) - 1, mulai - 1, -1):
            r = data_riwayat[i]
            print(
                f"  │ {r[0]:^6} │ {potong_teks(r[1], 23):<23} │ {potong_teks(r[2], 12):<12} │ "
                f"{potong_teks(r[5], 16):<16} │ {format_rupiah(r[6]):>8} │"
            )

        print("  └────────┴─────────────────────────┴──────────────┴──────────────────┴──────────┘")

    jeda_kembali()


def tampilkan_penutup(data_buku, data_riwayat):
    bersihkan_layar()
    total_koleksi = len(data_buku)
    jumlah_dipinjam = hitung_jumlah_status(data_buku, "DIPINJAM")
    total_peminjaman = len(data_riwayat)
    indeks_kutipan = (total_peminjaman % (len(daftar_kutipan) - 1)) + 1
    kutipan_penutup = daftar_kutipan[indeks_kutipan]

    tampilkan_header(
        "TERIMA KASIH TELAH BERKUNJUNG",
        "Sistem Perpustakaan Pendukung SDGs 4 - Pendidikan Berkualitas",
        82
    )
    print()
    print(f"  Ringkasan Sesi : {total_koleksi} koleksi buku | {jumlah_dipinjam} sedang dibaca | {total_peminjaman} total peminjaman")
    print()
    print("  Kutipan Literasi:")
    print(f"  \"{kutipan_penutup}\"")
    print()
    print("  Sampai jumpa kembali. Teruslah belajar dan berbagi ilmu!")
    print()
