# Modul 3: Fitur Katalog Buku (Lihat Daftar, Cari Buku, Tambah Buku Baru)

from data import DENDA_PER_HARI, kategori_pilihan
from tampilan import (
    bersihkan_layar,
    format_rupiah,
    hitung_jumlah_status,
    jeda_kembali,
    potong_teks,
    tampilkan_header,
    tampilkan_tabel_buku
)


def lihat_daftar_buku(data_buku):
    bersihkan_layar()
    tampilkan_header(
        "DAFTAR KOLEKSI BUKU PERPUSTAKAAN",
        "Mendukung SDGs 4: Pendidikan Berkualitas dan Akses Literasi Terbuka",
        117
    )
    print()

    if len(data_buku) == 0:
        print("  Belum ada koleksi buku yang tersimpan.")
    else:
        tampilkan_tabel_buku(data_buku)
        total = len(data_buku)
        tersedia = hitung_jumlah_status(data_buku, "TERSEDIA")
        dipinjam = hitung_jumlah_status(data_buku, "DIPINJAM")
        print()
        print(
            f"  Ringkasan : Total {total} buku | Tersedia: {tersedia} | "
            f"Dipinjam: {dipinjam} | Denda Terlambat: {format_rupiah(DENDA_PER_HARI)}/hari"
        )

    jeda_kembali()


def cari_buku(data_buku):
    bersihkan_layar()
    tampilkan_header(
        "PENCARIAN BUKU PERPUSTAKAAN",
        "Cari berdasarkan Judul Buku, Kode Buku, atau Kategori Edukasi",
        117
    )
    print()

    # Kumpulkan daftar kategori yang tersedia untuk panduan pencarian
    daftar_kategori_unik = []
    for i in range(len(data_buku)):
        kat = data_buku[i][3]
        if kat not in daftar_kategori_unik:
            daftar_kategori_unik.append(kat)

    teks_kategori = ""
    for i in range(len(daftar_kategori_unik)):
        if i == 0:
            teks_kategori = daftar_kategori_unik[i]
        else:
            teks_kategori = teks_kategori + ", " + daftar_kategori_unik[i]

    print(f"  Kategori tersedia : {teks_kategori}")
    print("  Contoh kata kunci : Python, TI01, Sains, Algoritma, Literasi")
    print("  Ketik 0 untuk kembali ke menu utama.")
    print()

    while True:
        kata_kunci = input("  Masukkan kata kunci pencarian : ").strip()
        if kata_kunci == "0":
            return
        if kata_kunci == "":
            print("  [!] Kata kunci tidak boleh kosong. Silakan coba lagi.")
        else:
            break

    kunci_kecil = kata_kunci.lower()
    hasil = []

    for i in range(len(data_buku)):
        kode_kecil = data_buku[i][0].lower()
        judul_kecil = data_buku[i][1].lower()
        kategori_kecil = data_buku[i][3].lower()

        if (kunci_kecil in kode_kecil) or (kunci_kecil in judul_kecil) or (kunci_kecil in kategori_kecil):
            hasil.append(data_buku[i])

    print()
    if len(hasil) > 0:
        print(f"  Ditemukan {len(hasil)} buku yang cocok dengan kata kunci '{kata_kunci}':")
        print()
        tampilkan_tabel_buku(hasil)
    else:
        print(f"  [!] Tidak ditemukan buku dengan kata kunci '{kata_kunci}'.")
        print("      Tips: Coba gunakan sebagian judul, kode (misal TI01), atau nama kategori.")

    jeda_kembali()


def tambah_buku_baru(data_buku):
    bersihkan_layar()
    tampilkan_header(
        "DONASI / TAMBAH BUKU EDUKASI BARU",
        "Perluas Akses Pengetahuan untuk Mendukung SDGs 4 (Quality Education)",
        82
    )
    print()

    # Tampilkan kode buku yang sudah dipakai agar mudah menghindari duplikasi
    daftar_kode = ""
    for i in range(len(data_buku)):
        if i == 0:
            daftar_kode = data_buku[i][0]
        else:
            daftar_kode = daftar_kode + ", " + data_buku[i][0]

    print(f"  Kode terdaftar : {daftar_kode}")
    print("  Ketik 0 pada input Kode Buku untuk batal kembali ke menu.")
    print()

    # Validasi kode buku (tidak kosong, tanpa spasi, 3-6 karakter, tidak duplikat)
    while True:
        kode_baru = input("  Kode Buku Baru (3-6 karakter) : ").strip()
        if kode_baru == "0":
            print("  Penambahan buku dibatalkan.")
            jeda_kembali()
            return

        kode_baru = kode_baru.upper()

        if kode_baru == "":
            print("  [!] Kode buku tidak boleh kosong.")
        elif " " in kode_baru:
            print("  [!] Kode buku tidak boleh mengandung spasi (contoh: TI07 atau ED02).")
        elif len(kode_baru) < 3 or len(kode_baru) > 6:
            print("  [!] Panjang kode buku harus antara 3 sampai 6 karakter.")
        else:
            duplikat = False
            for i in range(len(data_buku)):
                if data_buku[i][0].lower() == kode_baru.lower():
                    duplikat = True
                    break

            if duplikat:
                print(f"  [!] Kode '{kode_baru}' sudah digunakan. Silakan gunakan kode lain.")
            else:
                break

    # Validasi judul buku
    while True:
        judul_baru = input("  Judul Buku                    : ").strip()
        if judul_baru == "":
            print("  [!] Judul buku tidak boleh kosong.")
        elif len(judul_baru) < 3:
            print("  [!] Judul buku minimal 3 karakter.")
        else:
            break

    # Validasi nama penulis
    while True:
        penulis_baru = input("  Nama Penulis                  : ").strip()
        if penulis_baru == "":
            print("  [!] Nama penulis tidak boleh kosong.")
        elif penulis_baru.isdigit():
            print("  [!] Nama penulis tidak boleh hanya angka.")
        elif len(penulis_baru) < 2:
            print("  [!] Nama penulis minimal 2 karakter.")
        else:
            break

    # Pilih kategori edukasi atau ketik kategori baru
    print()
    print("  Pilih Kategori Edukasi:")
    for i in range(len(kategori_pilihan)):
        print(f"    {i + 1}. {kategori_pilihan[i]}")
    opsi_lain = len(kategori_pilihan) + 1
    print(f"    {opsi_lain}. Kategori Lainnya (ketik manual)")

    kategori_baru = ""
    while kategori_baru == "":
        pilih_kat = input(f"  Pilihan Kategori (1-{opsi_lain})        : ").strip()
        if pilih_kat == "" or not pilih_kat.isdigit():
            print(f"  [!] Masukkan angka 1 sampai {opsi_lain}.")
        else:
            nomor_kat = int(pilih_kat)
            if 1 <= nomor_kat <= len(kategori_pilihan):
                kategori_baru = kategori_pilihan[nomor_kat - 1]
            elif nomor_kat == opsi_lain:
                while True:
                    kat_manual = input("  Ketik Nama Kategori Baru      : ").strip()
                    if kat_manual == "":
                        print("  [!] Kategori tidak boleh kosong.")
                    elif kat_manual.isdigit():
                        print("  [!] Nama kategori tidak boleh hanya angka.")
                    else:
                        kategori_baru = kat_manual
                        break
            else:
                print(f"  [!] Pilihan tidak valid. Masukkan angka 1 sampai {opsi_lain}.")

    # Simpan buku baru ke list utama
    data_buku.append([kode_baru, judul_baru, penulis_baru, kategori_baru, "TERSEDIA", "-", 0])

    print()
    print("  ┌──────────────────────────────────────────────────────────────────┐")
    print(f"  │ {'BUKU EDUKASI BERHASIL DITAMBAHKAN':^64} │")
    print("  ├──────────────────────────────────────────────────────────────────┤")
    print(f"  │ {'Kode Buku':<16}: {kode_baru:<46} │")
    print(f"  │ {'Judul Buku':<16}: {potong_teks(judul_baru, 46):<46} │")
    print(f"  │ {'Penulis':<16}: {potong_teks(penulis_baru, 46):<46} │")
    print(f"  │ {'Kategori':<16}: {potong_teks(kategori_baru, 46):<46} │")
    print(f"  │ {'Status':<16}: {'[TERSEDIA]':<46} │")
    print("  └──────────────────────────────────────────────────────────────────┘")
    print()
    print("  Terima kasih atas kontribusi Anda memperkaya literasi SDGs 4!")

    jeda_kembali()
