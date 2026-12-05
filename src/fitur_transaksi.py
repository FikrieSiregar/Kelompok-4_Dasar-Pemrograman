# Modul 4: Fitur Transaksi (Peminjaman dan Pengembalian Buku + Denda)

from data import DENDA_PER_HARI, DURASI_MAKSIMAL
from tampilan import (
    bersihkan_layar,
    format_rupiah,
    jeda_kembali,
    potong_teks,
    tampilkan_header,
    tampilkan_tabel_buku,
    tampilkan_tabel_dipinjam
)


def pinjam_buku(data_buku, data_riwayat):
    bersihkan_layar()
    tampilkan_header(
        "PEMINJAMAN BUKU PERPUSTAKAAN",
        "Peminjaman Gratis (SDGs 4) | Batas 1-7 Hari | Denda Terlambat Rp1.000/hari",
        117
    )
    print()

    # Saring buku yang berstatus TERSEDIA beserta indeks aslinya
    buku_tersedia = []
    indeks_tersedia = []

    for i in range(len(data_buku)):
        if data_buku[i][4] == "TERSEDIA":
            buku_tersedia.append(data_buku[i])
            indeks_tersedia.append(i)

    if len(buku_tersedia) == 0:
        print("  [!] Maaf, seluruh koleksi buku sedang dipinjam saat ini.")
        print("      Silakan cek kembali nanti atau tambahkan buku donasi baru.")
        jeda_kembali()
        return

    print("  Daftar buku yang tersedia untuk dipinjam:")
    print()
    tampilkan_tabel_buku(buku_tersedia)
    print()
    print("  Ketik 0 untuk membatalkan peminjaman.")

    # Pilih buku menggunakan nomor urut tabel atau kode buku
    indeks_asli = -1
    while indeks_asli == -1:
        pilihan = input("  Pilih Nomor atau Kode Buku    : ").strip()

        if pilihan == "0":
            print("  Peminjaman dibatalkan.")
            jeda_kembali()
            return

        if pilihan == "":
            print("  [!] Input tidak boleh kosong.")
        elif pilihan.isdigit():
            nomor = int(pilihan)
            if 1 <= nomor <= len(indeks_tersedia):
                indeks_asli = indeks_tersedia[nomor - 1]
            else:
                print(f"  [!] Nomor tidak valid. Pilih antara 1 sampai {len(indeks_tersedia)}.")
        else:
            ketemu_di_semua = False
            for i in range(len(data_buku)):
                if data_buku[i][0].lower() == pilihan.lower():
                    ketemu_di_semua = True
                    if data_buku[i][4] == "TERSEDIA":
                        indeks_asli = i
                    else:
                        print(f"  [!] Buku '{data_buku[i][1]}' sedang dipinjam oleh {data_buku[i][5]}.")
                    break

            if not ketemu_di_semua:
                print("  [!] Kode buku tidak ditemukan. Periksa kembali kode pada tabel.")

    # Input dan validasi nama peminjam
    while True:
        nama_peminjam = input("  Masukkan Nama Peminjam        : ").strip()
        if nama_peminjam == "0":
            print("  Peminjaman dibatalkan.")
            jeda_kembali()
            return
        if nama_peminjam == "":
            print("  [!] Nama peminjam tidak boleh kosong.")
        elif nama_peminjam.isdigit():
            print("  [!] Nama peminjam tidak boleh hanya berisi angka.")
        elif len(nama_peminjam) < 2:
            print("  [!] Nama peminjam minimal terdiri dari 2 karakter.")
        else:
            break

    # Input dan validasi durasi pinjam (1 sampai 7 hari)
    while True:
        input_durasi = input(f"  Durasi Pinjam (1-{DURASI_MAKSIMAL} hari)      : ").strip()
        if input_durasi == "":
            print("  [!] Durasi pinjam tidak boleh kosong.")
        elif not input_durasi.isdigit():
            print("  [!] Masukkan angka bulat antara 1 sampai 7.")
        else:
            durasi = int(input_durasi)
            if 1 <= durasi <= DURASI_MAKSIMAL:
                break
            else:
                print(f"  [!] Durasi pinjam harus antara 1 sampai {DURASI_MAKSIMAL} hari.")

    # Perbarui status buku di daftar utama dan catat ke riwayat
    data_buku[indeks_asli][4] = "DIPINJAM"
    data_buku[indeks_asli][5] = nama_peminjam
    data_buku[indeks_asli][6] = durasi

    kode_buku = data_buku[indeks_asli][0]
    judul_buku = data_buku[indeks_asli][1]
    penulis_buku = data_buku[indeks_asli][2]
    kategori_buku = data_buku[indeks_asli][3]

    data_riwayat.append([kode_buku, judul_buku, nama_peminjam, durasi, 0, "Sedang Dipinjam", 0])
    nomor_transaksi = f"TRX-{len(data_riwayat):03d}"

    # Tampilkan bukti peminjaman yang rapi
    print()
    print("  ┌──────────────────────────────────────────────────────────────────┐")
    print(f"  │ {'BUKTI PEMINJAMAN BUKU PERPUSTAKAAN (SDGs 4)':^64} │")
    print("  ├──────────────────────────────────────────────────────────────────┤")
    print(f"  │ {'No. Transaksi':<18}: {nomor_transaksi:<44} │")
    print(f"  │ {'Nama Peminjam':<18}: {potong_teks(nama_peminjam, 44):<44} │")
    print(f"  │ {'Kode Buku':<18}: {kode_buku:<44} │")
    print(f"  │ {'Judul Buku':<18}: {potong_teks(judul_buku, 44):<44} │")
    print(f"  │ {'Penulis':<18}: {potong_teks(penulis_buku, 44):<44} │")
    print(f"  │ {'Kategori':<18}: {potong_teks(kategori_buku, 44):<44} │")
    print(f"  │ {'Durasi Pinjam':<18}: {f'{durasi} hari':<44} │")
    print(f"  │ {'Biaya Peminjaman':<18}: {'GRATIS (Rp0 - Mendukung SDGs 4)':<44} │")
    print(f"  │ {'Aturan Denda':<18}: {'Rp1.000/hari jika melewati batas pinjam':<44} │")
    print("  ├──────────────────────────────────────────────────────────────────┤")
    print(f"  │ {'Selamat membaca! Jaga buku dan kembalikan tepat waktu.':^64} │")
    print("  └──────────────────────────────────────────────────────────────────┘")

    jeda_kembali()


def kembalikan_buku(data_buku, data_riwayat):
    bersihkan_layar()
    tampilkan_header(
        "PENGEMBALIAN BUKU PERPUSTAKAAN",
        "Pengecekan Ketepatan Waktu & Perhitungan Denda Keterlambatan (Rp1.000/hari)",
        100
    )
    print()

    # Saring buku yang sedang dipinjam saja
    buku_dipinjam = []
    indeks_dipinjam = []

    for i in range(len(data_buku)):
        if data_buku[i][4] == "DIPINJAM":
            buku_dipinjam.append(data_buku[i])
            indeks_dipinjam.append(i)

    if len(buku_dipinjam) == 0:
        print("  Saat ini tidak ada buku yang sedang dipinjam.")
        print("  Seluruh koleksi buku tersedia di rak perpustakaan.")
        jeda_kembali()
        return

    print("  Daftar buku yang sedang dipinjam:")
    print()
    tampilkan_tabel_dipinjam(buku_dipinjam)
    print()
    print("  Ketik 0 untuk membatalkan pengembalian.")

    # Pilih buku yang akan dikembalikan
    indeks_asli = -1
    while indeks_asli == -1:
        pilihan = input("  Pilih Nomor atau Kode Buku    : ").strip()

        if pilihan == "0":
            print("  Pengembalian dibatalkan.")
            jeda_kembali()
            return

        if pilihan == "":
            print("  [!] Input tidak boleh kosong.")
        elif pilihan.isdigit():
            nomor = int(pilihan)
            if 1 <= nomor <= len(indeks_dipinjam):
                indeks_asli = indeks_dipinjam[nomor - 1]
            else:
                print(f"  [!] Nomor tidak valid. Pilih antara 1 sampai {len(indeks_dipinjam)}.")
        else:
            for i in range(len(indeks_dipinjam)):
                idx = indeks_dipinjam[i]
                if data_buku[idx][0].lower() == pilihan.lower():
                    indeks_asli = idx
                    break

            if indeks_asli == -1:
                print("  [!] Kode buku tidak ditemukan pada daftar buku yang sedang dipinjam.")

    # Ambil detail sebelum status direset
    kode_buku = data_buku[indeks_asli][0]
    judul_buku = data_buku[indeks_asli][1]
    nama_peminjam = data_buku[indeks_asli][5]
    durasi_rencana = data_buku[indeks_asli][6]

    print()
    print(f"  Buku dipilih  : [{kode_buku}] {judul_buku}")
    print(f"  Peminjam      : {nama_peminjam} (Batas pinjam: {durasi_rencana} hari)")

    # Input lama peminjaman aktual
    while True:
        input_aktual = input("  Jumlah hari peminjaman aktual : ").strip()
        if input_aktual == "":
            print("  [!] Jumlah hari tidak boleh kosong.")
        elif not input_aktual.isdigit():
            print("  [!] Masukkan angka bulat positif (contoh: 5).")
        else:
            hari_aktual = int(input_aktual)
            if hari_aktual >= 1:
                break
            else:
                print("  [!] Jumlah hari peminjaman minimal 1 hari.")

    # Hitung keterlambatan dan denda
    selisih = hari_aktual - durasi_rencana
    if selisih > 0:
        denda = selisih * DENDA_PER_HARI
        status_waktu = f"Terlambat {selisih} hari"
    elif selisih == 0:
        denda = 0
        status_waktu = "Tepat Waktu"
    else:
        denda = 0
        lebih_cepat = durasi_rencana - hari_aktual
        status_waktu = f"Lebih Cepat {lebih_cepat} hari"

    # Kembalikan status buku menjadi TERSEDIA
    data_buku[indeks_asli][4] = "TERSEDIA"
    data_buku[indeks_asli][5] = "-"
    data_buku[indeks_asli][6] = 0

    # Perbarui catatan transaksi yang masih terbuka pada riwayat peminjaman
    for i in range(len(data_riwayat) - 1, -1, -1):
        if data_riwayat[i][0] == kode_buku and data_riwayat[i][5] == "Sedang Dipinjam":
            data_riwayat[i][4] = hari_aktual
            data_riwayat[i][5] = status_waktu
            data_riwayat[i][6] = denda
            break

    # Tampilkan ringkasan pengembalian dan pengingat bila terlambat
    print()
    print("  ┌──────────────────────────────────────────────────────────────────┐")
    print(f"  │ {'BUKTI PENGEMBALIAN BUKU PERPUSTAKAAN':^64} │")
    print("  ├──────────────────────────────────────────────────────────────────┤")
    print(f"  │ {'Kode & Judul':<18}: {potong_teks(kode_buku + ' - ' + judul_buku, 44):<44} │")
    print(f"  │ {'Nama Peminjam':<18}: {potong_teks(nama_peminjam, 44):<44} │")
    print(f"  │ {'Batas Pinjam':<18}: {f'{durasi_rencana} hari':<44} │")
    print(f"  │ {'Pinjam Aktual':<18}: {f'{hari_aktual} hari':<44} │")
    print(f"  │ {'Ketepatan Waktu':<18}: {status_waktu:<44} │")
    print(f"  │ {'Status Buku Kini':<18}: {'[TERSEDIA]':<44} │")
    print(f"  │ {'Total Denda':<18}: {format_rupiah(denda):<44} │")
    print("  └──────────────────────────────────────────────────────────────────┘")
    print()

    if selisih > 0:
        print("  [PENGINGAT KETERLAMBATAN]")
        print(f"  Pengembalian terlambat {selisih} hari dari batas pinjam ({durasi_rencana} hari).")
        print(f"  Rincian Denda : {selisih} hari x {format_rupiah(DENDA_PER_HARI)} = {format_rupiah(denda)}")
        print("  Pengingat     : Mohon mengembalikan buku tepat waktu agar mahasiswa dan")
        print("                  pembaca lain juga dapat segera mengakses buku ini.")
    else:
        print("  [APRESIASI LITERASI]")
        print("  Terima kasih telah mengembalikan buku tepat waktu tanpa denda!")
        print("  Disiplin membaca Anda turut mendukung ekosistem pendidikan berkualitas (SDGs 4).")

    jeda_kembali()
