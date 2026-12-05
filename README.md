<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1e3a8a,50:2563eb,100:10b981&height=200&section=header&text=📚%20Perpustakaan%20SDGs%204&fontSize=42&fontColor=ffffff&fontAlignY=35&desc=Sistem%20Peminjaman%20%26%20Pengembalian%20Buku%20Berbasis%20Python&descAlignY=58&descSize=16" width="100%" alt="header"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1200&color=2563EB&center=true&vCenter=true&width=620&lines=Halo!+Selamat+datang+di+project+kami+%F0%9F%91%8B;Pinjam+buku+GRATIS%2C+telat+cuma+Rp1.000%2Fhari+%F0%9F%98%86;6+modul+Python%2C+7+menu%2C+0+error+%F0%9F%90%8D;Mendukung+SDGs+4+%E2%80%93+Quality+Education+%F0%9F%8E%93" alt="Typing SVG"/>

<br/>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Tampilan-Terminal%20(CLI)-111827?style=for-the-badge&logo=windowsterminal&logoColor=white)
![SDGs 4](https://img.shields.io/badge/SDGs%204-Quality%20Education-C5192D?style=for-the-badge)
<br/>
![Modul](https://img.shields.io/badge/Modul-6%20File-8B5CF6?style=flat-square)
![Menu](https://img.shields.io/badge/Menu-7%20Fitur-0EA5E9?style=flat-square)
![Testing](https://img.shields.io/badge/Black--Box%20Test-10%2F10%20Lulus-22C55E?style=flat-square)
![Library](https://img.shields.io/badge/Library-cuma%20os%20aja-F59E0B?style=flat-square)
![Kelompok](https://img.shields.io/badge/Kelompok%204-KOM%20B2%2026-EC4899?style=flat-square)

**Project Akhir Mata Kuliah Dasar Pemrograman** <br/>
D-3 Teknik Informatika · Fakultas Vokasi · Universitas Sumatera Utara · 2026

</div>

---

## 🗂️ Daftar Isi

<details open>
<summary><b>Klik buat buka / tutup daftar isi</b></summary>

1. [👋 Kenalan Dulu Sama Project Ini](#-kenalan-dulu-sama-project-ini)
2. [✨ Fitur-Fitur yang Ada](#-fitur-fitur-yang-ada)
3. [🔄 Alur Flowchart Program](#-alur-flowchart-program)
4. [🧩 Struktur Folder & Arsitektur Modul](#-struktur-folder--arsitektur-modul)
5. [🧠 Konsep Daspro yang Kami Pakai](#-konsep-daspro-yang-kami-pakai)
6. [🚀 Cara Menjalankan Program](#-cara-menjalankan-program)
7. [💻 Contoh Tampilan di Terminal](#-contoh-tampilan-di-terminal)
8. [🎮 Mini Kuis: Hitung Dendanya!](#-mini-kuis-hitung-dendanya)
9. [✅ Hasil Pengujian (Black-Box)](#-hasil-pengujian-black-box)
10. [🚧 Kekurangan & Rencana ke Depan](#-kekurangan--rencana-ke-depan)
11. [👥 Tim Kami](#-tim-kami)

</details>

---

## 👋 Kenalan Dulu Sama Project Ini

Jadi gini, waktu kami mikirin mau bikin project apa buat tugas Daspro, kami kepikiran sama **perpustakaan**. Ternyata masih banyak perpustakaan kecil atau ruang baca yang nyatat peminjaman pakai **buku tulis manual** 📝. Masalahnya:

- 🔍 Nyari buku jadi lama
- ✍️ Nama peminjam atau kode buku sering salah tulis
- 🧮 Ngitung denda keterlambatan sering keliru
- 📊 Susah ngelihat laporan cepat (buku mana yang ada, mana yang lagi dipinjam)

Nah, dari situ kami bikin **Sistem Peminjaman dan Pengembalian Buku Perpustakaan** pakai **Python**. Programnya jalan di terminal (CLI), dan kodenya kami pecah jadi **6 file/modul** biar rapi dan gampang dikerjain bareng-bareng.

> [!NOTE]
> **Kenapa ada SDGs 4-nya?** 🎓 SDGs 4 itu *Quality Education* atau Pendidikan Berkualitas. Kami masukin semangat itu langsung ke programnya: **pinjam buku gratis (Rp0)**, ada fitur **donasi buku**, ada **pesan apresiasi** kalau balikin tepat waktu, sama **statistik literasi**. Kecil sih, tapi semoga ada artinya 😄

---

## ✨ Fitur-Fitur yang Ada

Programnya punya **7 menu utama**. Klik tiap menu buat lihat penjelasannya 👇

| No | Menu | Fungsi di Kode | File |
|:--:|------|----------------|------|
| 1️⃣ | 📖 Lihat Daftar Buku | `lihat_daftar_buku()` | `fitur_katalog.py` |
| 2️⃣ | 🔍 Cari Buku | `cari_buku()` | `fitur_katalog.py` |
| 3️⃣ | 📤 Pinjam Buku | `pinjam_buku()` | `fitur_transaksi.py` |
| 4️⃣ | 📥 Kembalikan Buku + Denda | `kembalikan_buku()` | `fitur_transaksi.py` |
| 5️⃣ | 🎁 Tambah Buku (Donasi) | `tambah_buku_baru()` | `fitur_katalog.py` |
| 6️⃣ | 📊 Statistik Literasi SDGs 4 | `tampilkan_statistik()` | `fitur_laporan.py` |
| 7️⃣ | 👋 Keluar Program | `tampilkan_penutup()` | `fitur_laporan.py` |

<details>
<summary>📖 <b>[1] Lihat Daftar Buku</b></summary>
<br/>

Nampilin semua koleksi buku dalam bentuk **tabel 7 kolom** (No, Kode, Judul, Penulis, Kategori, Status, Peminjam). Di bawahnya ada ringkasan jumlah buku yang tersedia, yang lagi dipinjam, plus info denda **Rp1.000/hari**.

Data awalnya ada **15 buku** dari **7 kategori**: Teknik Informatika, Teknologi, Literasi, Pendidikan, Sains, Bahasa, dan Pengembangan Diri.

</details>

<details>
<summary>🔍 <b>[2] Cari Buku</b></summary>
<br/>

Bisa nyari pakai **sebagian judul**, **kode buku**, atau **nama kategori**. Hurufnya diubah ke huruf kecil dulu pakai `.lower()`, jadi mau ngetik `python`, `PYTHON`, atau `PyThOn` hasilnya tetap sama 😎

- Input kosong bakal ditolak
- Ketik `0` buat balik ke menu

</details>

<details>
<summary>📤 <b>[3] Pinjam Buku</b></summary>
<br/>

Program cuma nampilin buku yang statusnya **TERSEDIA**. Terus kita bisa milih pakai **nomor urut** atau **kode buku**. Ada beberapa pengecekan (validasi) biar datanya nggak ngaco:

- ❌ Buku yang lagi dipinjam orang lain → ditolak (dikasih tau siapa yang minjam)
- ❌ Nama peminjam isinya angka doang / kurang dari 2 huruf → ditolak
- ❌ Durasi di luar **1–7 hari** → ditolak

Kalau semua aman, status buku berubah jadi **DIPINJAM** dan muncul **bukti peminjaman** dengan nomor transaksi `TRX-xxx`. Biayanya? **GRATIS** 🎉

</details>

<details>
<summary>📥 <b>[4] Kembalikan Buku + Hitung Denda</b></summary>
<br/>

Program nampilin buku yang lagi **DIPINJAM**, terus kita masukin **berapa hari bukunya beneran dipinjam**. Abis itu program ngitung:

```
selisih = hari_aktual - durasi_rencana
```

| Kondisi | Status | Denda |
|---------|--------|-------|
| `selisih > 0` | ⏰ Terlambat X hari | `selisih × Rp1.000` |
| `selisih == 0` | ✅ Tepat Waktu | Rp0 |
| `selisih < 0` | 🚀 Lebih Cepat X hari | Rp0 |

Status buku balik jadi **TERSEDIA**, riwayat diperbarui, dan muncul **pengingat** (kalau telat) atau **apresiasi literasi** (kalau tepat waktu).

</details>

<details>
<summary>🎁 <b>[5] Tambah Buku Edukasi Baru (Donasi)</b></summary>
<br/>

Buat nambahin buku baru ke koleksi. Validasinya lumayan banyak nih:

- Kode buku **3–6 karakter**, **tanpa spasi**, otomatis jadi **huruf kapital**, dan **nggak boleh dobel**
- Judul minimal **3 karakter**
- Nama penulis bukan angka doang, minimal **2 karakter**
- Pilih dari **7 kategori standar** atau ketik kategori sendiri (opsi ke-8)

</details>

<details>
<summary>📊 <b>[6] Statistik Literasi SDGs 4</b></summary>
<br/>

Nampilin ringkasan perpustakaan lengkap sama **progress bar** dari karakter blok `█░`:

- Total koleksi, persentase buku tersedia & lagi dibaca
- Total transaksi + yang udah dikembalikan
- Total denda terkumpul
- Tabel sebaran buku per kategori (dihitung pakai **nested loop**)
- **5 riwayat peminjaman terbaru**

</details>

<details>
<summary>👋 <b>[7] Keluar Program</b></summary>
<br/>

Nampilin ringkasan sesi dan **kutipan literasi** yang dipilih pakai rumus modulo:

```python
indeks_kutipan = (total_peminjaman % (len(daftar_kutipan) - 1)) + 1
```

Jadi kutipannya bisa beda-beda tergantung jumlah transaksi. Lumayan buat penutup yang manis ✨

</details>

---

## 🔄 Alur Flowchart Program

Sebelum ngoding, kami bikin flowchart dulu biar semua anggota paham alurnya dan modul-modulnya nggak tabrakan. Ini versi ringkas dari flowchart yang ada di makalah kami 👇

### 🏠 1. Alur Utama Program (`main.py`)

```mermaid
flowchart TD
    A(["▶ Mulai: jalankan main.py"]) --> B["Muat data awal dari data.py<br/>15 buku, 3 riwayat, 7 kategori<br/>DENDA_PER_HARI = 1000, DURASI_MAKSIMAL = 7"]
    B --> C["berjalan = True"]
    C --> D{"berjalan == True?"}
    D -->|Tidak| Z(["⏹ Selesai"])
    D -->|Ya| E["bersihkan_layar()<br/>hitung status koleksi"]
    E --> F[/"Tampilkan header SDGs 4, kutipan,<br/>dan Menu Utama 1-7"/]
    F --> G[/"Input pilihan menu"/]
    G --> H{"Cek pilihan<br/>if - elif - else"}

    H -->|1| M1["Lihat Daftar Buku"]
    H -->|2| M2["Cari Buku"]
    H -->|3| M3["Pinjam Buku"]
    H -->|4| M4["Kembalikan Buku"]
    H -->|5| M5["Tambah Buku Baru"]
    H -->|6| M6["Statistik SDGs 4"]
    H -->|7| M7["Layar Penutup<br/>berjalan = False"]
    H -->|lainnya| ERR["Pesan: pilihan tidak valid"]

    M1 & M2 & M3 & M4 & M5 & M6 & ERR --> J[/"jeda_kembali()<br/>Tekan Enter"/]
    J --> D
    M7 --> D

    classDef mulai fill:#1e3a8a,stroke:#0f172a,color:#ffffff
    classDef proses fill:#eff6ff,stroke:#2563eb,color:#0f172a
    classDef keputusan fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef katalog fill:#dbeafe,stroke:#2563eb,color:#0f172a
    classDef transaksi fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef keluar fill:#ffedd5,stroke:#ea580c,color:#7c2d12
    classDef salah fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    class A,Z mulai
    class B,C,E,F,G,J proses
    class D,H keputusan
    class M1,M2,M5,M6 katalog
    class M3,M4 transaksi
    class M7 keluar
    class ERR salah
```

### 📤 2. Alur Peminjaman Buku (`pinjam_buku`)

<details open>
<summary><b>Klik buat buka / tutup flowchart peminjaman</b></summary>
<br/>

```mermaid
flowchart TD
    P0(["Mulai Pinjam"]) --> P1["Saring buku yang statusnya TERSEDIA"]
    P1 --> P2{"Ada buku tersedia?"}
    P2 -->|Tidak| PX[/"Info: semua buku sedang dipinjam"/]
    P2 -->|Ya| P3[/"Tampil tabel buku tersedia<br/>Input nomor / kode buku"/]
    P3 --> P4{"Nomor/kode valid<br/>dan TERSEDIA?"}
    P4 -->|Tidak| P4E["Pesan error /<br/>info buku sedang dipinjam"] --> P3
    P4 -->|Ya| P5[/"Input nama peminjam"/]
    P5 --> P6{"Nama valid?<br/>bukan angka, min. 2 huruf"}
    P6 -->|Tidak| P6E["Pesan: nama tidak valid"] --> P5
    P6 -->|Ya| P7[/"Input durasi pinjam"/]
    P7 --> P8{"Durasi 1 sampai 7 hari?"}
    P8 -->|Tidak| P8E["Pesan: masukkan angka 1-7"] --> P7
    P8 -->|Ya| P9["Ubah status jadi DIPINJAM<br/>simpan peminjam & durasi<br/>catat ke riwayat"]
    P9 --> P10[/"Cetak Bukti Peminjaman TRX-xxx<br/>Biaya: GRATIS"/]
    P10 --> PEND(["Jeda & kembali ke menu"])
    PX --> PEND
    P3 -. ketik 0 = batal .-> PEND

    classDef mulai fill:#1e3a8a,stroke:#0f172a,color:#ffffff
    classDef proses fill:#eff6ff,stroke:#2563eb,color:#0f172a
    classDef keputusan fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef gagal fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef sukses fill:#dcfce7,stroke:#16a34a,color:#14532d
    class P0,PEND mulai
    class P1,P3,P5,P7,PX proses
    class P2,P4,P6,P8 keputusan
    class P4E,P6E,P8E gagal
    class P9,P10 sukses
```

</details>

### 📥 3. Alur Pengembalian Buku & Denda (`kembalikan_buku`)

<details open>
<summary><b>Klik buat buka / tutup flowchart pengembalian</b></summary>
<br/>

```mermaid
flowchart TD
    K0(["Mulai Kembalikan"]) --> K1["Saring buku yang statusnya DIPINJAM"]
    K1 --> K2{"Ada buku dipinjam?"}
    K2 -->|Tidak| KX[/"Info: tidak ada buku dipinjam"/]
    K2 -->|Ya| K3[/"Tampil tabel buku dipinjam<br/>Input nomor / kode buku"/]
    K3 --> K4{"Cocok di daftar<br/>buku dipinjam?"}
    K4 -->|Tidak| K4E["Pesan: kode tidak ditemukan"] --> K3
    K4 -->|Ya| K5[/"Input hari pinjam aktual"/]
    K5 --> K6{"Angka bulat<br/>minimal 1?"}
    K6 -->|Tidak| K6E["Pesan: masukkan angka >= 1"] --> K5
    K6 -->|Ya| K7["selisih = hari_aktual - durasi_rencana"]
    K7 --> K8{"selisih > 0?<br/>Terlambat?"}
    K8 -->|Ya| K9["denda = selisih x Rp1.000<br/>status = Terlambat X hari"]
    K8 -->|Tidak| K10["denda = Rp0<br/>status = Tepat Waktu / Lebih Cepat"]
    K9 --> K11["Reset buku jadi TERSEDIA<br/>update riwayat_peminjaman"]
    K10 --> K11
    K11 --> K12[/"Cetak Bukti Pengembalian<br/>+ Pengingat / Apresiasi Literasi"/]
    K12 --> KEND(["Jeda & kembali ke menu"])
    KX --> KEND
    K3 -. ketik 0 = batal .-> KEND

    classDef mulai fill:#1e3a8a,stroke:#0f172a,color:#ffffff
    classDef proses fill:#eff6ff,stroke:#2563eb,color:#0f172a
    classDef keputusan fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef gagal fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef sukses fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef hitung fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    class K0,KEND mulai
    class K1,K3,K5,KX proses
    class K2,K4,K6,K8 keputusan
    class K4E,K6E,K9 gagal
    class K10,K11,K12 sukses
    class K7 hitung
```

</details>

### 🛠️ 4. Alur Kami Ngerjain Project Ini

<details>
<summary><b>Penasaran gimana proses kami dari nol sampai jadi? Klik di sini 👀</b></summary>
<br/>

```mermaid
flowchart LR
    S(["Mulai"]) --> A1["1. Identifikasi Masalah<br/>& Analisis Kebutuhan"]
    A1 --> A2["2. Studi Literatur"]
    A2 --> A3["3. Rancang Konsep<br/>& 6 Modul"]
    A3 --> A4["4. Ngoding"]
    A4 --> A5["5. Uji Coba<br/>Menu 1-7"]
    A5 --> Q{"Udah jalan<br/>sesuai rencana?"}
    Q -->|"Belum, perbaiki"| A4
    Q -->|Udah| A6["6. Rapihin Fitur<br/>& Tampilan"]
    A6 --> A7["7. Nulis Makalah"]
    A7 --> E(["Selesai 🎉"])

    classDef mulai fill:#1e3a8a,stroke:#0f172a,color:#ffffff
    classDef proses fill:#eff6ff,stroke:#2563eb,color:#0f172a
    classDef keputusan fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef akhir fill:#dcfce7,stroke:#16a34a,color:#14532d
    class S,E mulai
    class A1,A2,A3,A4,A5 proses
    class Q keputusan
    class A6,A7 akhir
```

Jujur, tahap yang paling lama itu **ngoding** (sekitar 7 hari) 😅. Soalnya banyak bolak-balik antara nulis kode → uji coba → nemu error / tabel nggak lurus → benerin lagi.

</details>

---

## 🧩 Struktur Folder & Arsitektur Modul

```
📦 ProjectPerpustakaan.sdgs4
 ┣ 📄 README.md               ← file yang lagi kamu baca ini
 ┗ 📂 src
   ┣ 🗃️ data.py               ← data awal buku, riwayat, kategori, kutipan & konstanta
   ┣ 🎨 tampilan.py           ← fungsi bantu tampilan (header, tabel, rupiah, progress bar)
   ┣ 📖 fitur_katalog.py      ← menu 1, 2, 5 (lihat, cari, tambah buku)
   ┣ 🔁 fitur_transaksi.py    ← menu 3, 4 (pinjam & kembalikan + denda)
   ┣ 📊 fitur_laporan.py      ← menu 6, 7 (statistik & penutup)
   ┗ 🚀 main.py               ← program utama, JALANKAN FILE INI
```

Kode kami bagi jadi **3 lapisan** biar nggak numpuk di satu file panjang:

```mermaid
flowchart TD
    MAIN["🚀 main.py<br/>Pengatur Menu Utama"]

    subgraph FITUR["Lapisan Fitur"]
        KAT["📖 fitur_katalog.py<br/>lihat, cari, tambah"]
        TRX["🔁 fitur_transaksi.py<br/>pinjam, kembalikan"]
        LAP["📊 fitur_laporan.py<br/>statistik, penutup"]
    end

    subgraph DASAR["Lapisan Dasar"]
        DATA["🗃️ data.py<br/>data & konstanta"]
        TAMP["🎨 tampilan.py<br/>fungsi tampilan + os"]
    end

    MAIN --> KAT & TRX & LAP
    KAT & TRX & LAP --> DATA & TAMP
    MAIN --> DATA & TAMP

    classDef utama fill:#1e3a8a,stroke:#0f172a,color:#ffffff
    classDef fitur fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef dasar fill:#fef3c7,stroke:#d97706,color:#78350f
    class MAIN utama
    class KAT,TRX,LAP fitur
    class DATA,TAMP dasar
```

<details>
<summary>📏 <b>Detail tiap modul (jumlah baris & isinya)</b></summary>
<br/>

| No | File | Baris | Isi Utama | Import Dari |
|:--:|------|:-----:|-----------|-------------|
| 1 | `data.py` | 49 | `daftar_buku`, `riwayat_peminjaman`, `kategori_pilihan`, `daftar_kutipan`, `DENDA_PER_HARI`, `DURASI_MAKSIMAL` | – (mandiri) |
| 2 | `tampilan.py` | 112 | 9 fungsi bantu: `bersihkan_layar`, `jeda_kembali`, `potong_teks`, `format_rupiah`, `buat_bar_persen`, `tampilkan_header`, `tampilkan_tabel_buku`, `tampilkan_tabel_dipinjam`, `hitung_jumlah_status` | `os` |
| 3 | `fitur_katalog.py` | 217 | `lihat_daftar_buku`, `cari_buku`, `tambah_buku_baru` | `data`, `tampilan` |
| 4 | `fitur_transaksi.py` | 275 | `pinjam_buku`, `kembalikan_buku` | `data`, `tampilan` |
| 5 | `fitur_laporan.py` | 132 | `tampilkan_statistik`, `tampilkan_penutup` | `data`, `tampilan` |
| 6 | `main.py` | 73 | `jalankan_program()` → menu 1–7 | semua modul di atas |

</details>

<details>
<summary>🗃️ <b>Struktur data nested list (indeks [0] sampai [6])</b></summary>
<br/>

Kami sengaja **nggak pakai dictionary** atau database, cukup pakai **list bersarang (nested list)** yang tiap barisnya punya 7 posisi indeks tetap:

| Indeks | `daftar_buku` | Tipe | `riwayat_peminjaman` | Tipe |
|:------:|---------------|:----:|----------------------|:----:|
| `[0]` | kode (misal `"TI01"`) | `str` | kode buku | `str` |
| `[1]` | judul buku | `str` | judul buku | `str` |
| `[2]` | penulis | `str` | nama peminjam | `str` |
| `[3]` | kategori | `str` | durasi rencana (1–7 hari) | `int` |
| `[4]` | status (`TERSEDIA`/`DIPINJAM`) | `str` | durasi aktual (0 kalau belum balik) | `int` |
| `[5]` | peminjam (`"-"` kalau tersedia) | `str` | status kembali / ketepatan | `str` |
| `[6]` | durasi pinjam (hari) | `int` | denda (Rp) | `int` |

Contohnya:

```python
# [kode, judul, penulis, kategori, status, peminjam, durasi]
["TI03", "Rekayasa Perangkat Lunak", "Rosa & Shalahuddin", "Teknik Informatika", "DIPINJAM", "Alya Putri", 5]
```

Jadi kalau mau cek status buku tinggal panggil `daftar_buku[i][4]` 👌

</details>

---

## 🧠 Konsep Daspro yang Kami Pakai

Project ini sebenernya rangkuman dari materi yang kami pelajari selama satu semester:

| Konsep | Sintaks | Dipakai Buat Apa |
|--------|---------|------------------|
| 📦 **List & Nested List** | `[...]`, `.append()`, `[i][j]` | Nyimpen data buku, riwayat, kategori, dan kutipan |
| 🔀 **Percabangan** | `if`, `elif`, `else`, `and`, `or` | Milih menu, nolak input yang salah, nentuin denda |
| 🔁 **Perulangan** | `while`, `for`, nested loop | Ngulang menu, minta input ulang, nelusurin buku, hitung statistik |
| 🧱 **Fungsi & Modular** | `def`, `return`, `from ... import` | Mecah kode jadi 6 file biar rapi dan bisa dipakai ulang |

<details>
<summary>💡 <b>Contoh potongan kode favorit kami</b></summary>
<br/>

**Ngitung denda (percabangan 3 kondisi):**

```python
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
```

**Validasi input pakai `while True` + `break`:**

```python
while True:
    nama_peminjam = input("  Masukkan Nama Peminjam        : ").strip()
    if nama_peminjam == "":
        print("  [!] Nama peminjam tidak boleh kosong.")
    elif nama_peminjam.isdigit():
        print("  [!] Nama peminjam tidak boleh hanya berisi angka.")
    elif len(nama_peminjam) < 2:
        print("  [!] Nama peminjam minimal terdiri dari 2 karakter.")
    else:
        break
```

**Format Rupiah sederhana:**

```python
def format_rupiah(nominal):
    teks_angka = f"{nominal:,}"
    return "Rp" + teks_angka.replace(",", ".")   # 2000 -> Rp2.000
```

</details>

---

## 🚀 Cara Menjalankan Program

> [!IMPORTANT]
> Pastikan **Python 3** udah ke-install di laptop kamu. Cek dulu pakai `python --version` di terminal.

**Langkah 1** – Download atau clone project ini, terus buka foldernya.

**Langkah 2** – Masuk ke folder `src`:

```bash
cd src
```

**Langkah 3** – Jalanin program utamanya:

```bash
python main.py
```

**Langkah 4** – Ketik angka <kbd>1</kbd> sampai <kbd>7</kbd> terus tekan <kbd>Enter</kbd> buat milih menu. Di dalam fitur, ketik <kbd>0</kbd> kalau mau batal dan balik ke menu utama.

> [!TIP]
> Tabel paling lebar di program ini **117 karakter**, jadi lebarin aja jendela terminalnya (atau maximize) biar garis tabelnya lurus dan nggak turun ke bawah 😉

> [!WARNING]
> Datanya masih disimpan di **memori (list)**, belum ke file atau database. Jadi semua perubahan (pinjam, kembalikan, tambah buku) **bakal balik ke kondisi awal** kalau programnya ditutup dan dijalanin ulang.

---

## 💻 Contoh Tampilan di Terminal

Ini tampilan asli waktu programnya dijalanin (diambil langsung dari output terminal):

<details open>
<summary>🏠 <b>Menu Utama</b></summary>

```text
╔════════════════════════════════════════════════════════════════════════════════╗
║               SISTEM PEMINJAMAN & PENGEMBALIAN BUKU PERPUSTAKAAN               ║
║         Mendukung SDGs 4 (Quality Education / Pendidikan Berkualitas)          ║
╚════════════════════════════════════════════════════════════════════════════════╝

  "Pendidikan adalah senjata paling ampuh untuk mengubah dunia. - Nelson Mandela"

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

  Pilih menu (1-7) :
```

</details>

<details>
<summary>📤 <b>Bukti Peminjaman</b> (pinjam TI01 atas nama Hesekiel Sihite, 5 hari)</summary>

```text
  ┌──────────────────────────────────────────────────────────────────┐
  │           BUKTI PEMINJAMAN BUKU PERPUSTAKAAN (SDGs 4)            │
  ├──────────────────────────────────────────────────────────────────┤
  │ No. Transaksi     : TRX-004                                      │
  │ Nama Peminjam     : Hesekiel Sihite                              │
  │ Kode Buku         : TI01                                         │
  │ Judul Buku        : Algoritma & Pemrograman                      │
  │ Penulis           : Rinaldi Munir                                │
  │ Kategori          : Teknik Informatika                           │
  │ Durasi Pinjam     : 5 hari                                       │
  │ Biaya Peminjaman  : GRATIS (Rp0 - Mendukung SDGs 4)              │
  │ Aturan Denda      : Rp1.000/hari jika melewati batas pinjam      │
  ├──────────────────────────────────────────────────────────────────┤
  │      Selamat membaca! Jaga buku dan kembalikan tepat waktu.      │
  └──────────────────────────────────────────────────────────────────┘
```

</details>

<details>
<summary>📥 <b>Bukti Pengembalian</b> (TI03 batas 5 hari, dibalikin hari ke-7 → telat 😬)</summary>

```text
  ┌──────────────────────────────────────────────────────────────────┐
  │               BUKTI PENGEMBALIAN BUKU PERPUSTAKAAN               │
  ├──────────────────────────────────────────────────────────────────┤
  │ Kode & Judul      : TI03 - Rekayasa Perangkat Lunak              │
  │ Nama Peminjam     : Alya Putri                                   │
  │ Batas Pinjam      : 5 hari                                       │
  │ Pinjam Aktual     : 7 hari                                       │
  │ Ketepatan Waktu   : Terlambat 2 hari                             │
  │ Status Buku Kini  : [TERSEDIA]                                   │
  │ Total Denda       : Rp2.000                                      │
  └──────────────────────────────────────────────────────────────────┘

  [PENGINGAT KETERLAMBATAN]
  Pengembalian terlambat 2 hari dari batas pinjam (5 hari).
  Rincian Denda : 2 hari x Rp1.000 = Rp2.000
  Pengingat     : Mohon mengembalikan buku tepat waktu agar mahasiswa dan
                  pembaca lain juga dapat segera mengakses buku ini.
```

</details>

---

## 🎮 Mini Kuis: Hitung Dendanya!

Udah baca alur pengembaliannya? Coba tebak dulu sebelum buka jawabannya 😏

> Aturannya: **denda = (hari aktual − batas pinjam) × Rp1.000**, dan kalau hasilnya ≤ 0 berarti **nggak kena denda**.

<details>
<summary>❓ <b>Soal 1:</b> Raka minjam <i>Python Crash Course</i> dengan batas <b>7 hari</b>, dibalikin hari ke-<b>7</b>. Dendanya berapa?</summary>
<br/>

✅ **Rp0** – selisihnya `7 - 7 = 0`, jadi statusnya **Tepat Waktu** dan Raka dapet pesan apresiasi literasi 🎉

</details>

<details>
<summary>❓ <b>Soal 2:</b> Budi minjam <i>Kalkulus Jilid 1</i> dengan batas <b>4 hari</b>, tapi baru dibalikin hari ke-<b>9</b>. Dendanya berapa?</summary>
<br/>

✅ **Rp5.000** – selisihnya `9 - 4 = 5` hari, jadi `5 × Rp1.000 = Rp5.000`. Statusnya **Terlambat 5 hari** 😅

</details>

<details>
<summary>❓ <b>Soal 3:</b> Kamu minjam buku <b>6 hari</b>, tapi udah selesai baca dan balikin di hari ke-<b>2</b>. Gimana?</summary>
<br/>

✅ **Rp0** – selisihnya `2 - 6 = -4`, jadi statusnya **Lebih Cepat 4 hari**. Rajin banget kamu 👏

</details>

<details>
<summary>❓ <b>Soal 4 (jebakan):</b> Bisa nggak minjam buku selama <b>10 hari</b>?</summary>
<br/>

❌ **Nggak bisa!** Durasi maksimal itu **7 hari** (`DURASI_MAKSIMAL = 7`). Kalau ngetik 10, program bakal nolak dan minta input ulang:
```text
  [!] Durasi pinjam harus antara 1 sampai 7 hari.
```

</details>

---

## ✅ Hasil Pengujian (Black-Box)

Kami ngetes semua menu pakai metode **black-box testing**, artinya kami cuma ngecek *input → output* tanpa ngintip ke dalam kode. Dites di **Python 3.14** di terminal VS Code (Windows).

![Progress](https://img.shields.io/badge/Skenario%20Lulus-10%20dari%2010-22C55E?style=for-the-badge)

<details>
<summary><b>Klik buat lihat tabel hasil pengujian lengkap 📋</b></summary>
<br/>

| No | Skenario | Input | Hasil | Status |
|:--:|----------|-------|-------|:------:|
| 1 | Menu utama (input salah) | `9` | Muncul pesan pilihan tidak valid, balik ke menu | ✅ |
| 2 | Menu 1: Lihat daftar buku | `1` | Tabel 15 buku tampil (12 tersedia, 3 dipinjam) | ✅ |
| 3 | Menu 2: Cari buku | kosong → `Python` | Input kosong ditolak, `Python` nemu TK01 | ✅ |
| 4 | Menu 3: Validasi pinjam | `TI03`, `12345`, `10` | Semua ditolak dengan pesan yang jelas | ✅ |
| 5 | Menu 3: Pinjam berhasil | `TI01`, `Hesekiel Sihite`, `5` | TI01 jadi DIPINJAM, bukti TRX-004 gratis | ✅ |
| 6 | Menu 4: Balikin telat | TI03 (batas 5), aktual `7` | Terlambat 2 hari, denda Rp2.000 | ✅ |
| 7 | Menu 4: Balikin tepat waktu | TK01 (batas 7), aktual `7` | Tepat Waktu, denda Rp0, ada apresiasi | ✅ |
| 8 | Menu 5: Tambah buku | `TI01` → `TI07` | TI01 ditolak (dobel), TI07 tersimpan | ✅ |
| 9 | Menu 6: Statistik | `6` | 16 buku, 14 tersedia (87.5%), 2 dibaca (12.5%), denda Rp2.000 | ✅ |
| 10 | Menu 7: Keluar | `7` | Ringkasan sesi + kutipan tampil, program berhenti rapi | ✅ |

</details>

---

## 🚧 Kekurangan & Rencana ke Depan

Kami sadar program ini masih jauh dari sempurna, namanya juga masih semester 1 🙏. Ini beberapa hal yang pengen kami tambahin nanti:

- [x] Pinjam & kembalikan buku dengan denda otomatis
- [x] Validasi input di semua fitur
- [x] Statistik literasi + progress bar
- [x] Kode dipecah jadi 6 modul
- [ ] 💾 Simpan data permanen ke **JSON / CSV / SQLite** biar nggak hilang pas program ditutup
- [ ] 📅 Pakai modul **`datetime`** biar tanggal pinjam & keterlambatan kehitung otomatis
- [ ] ✏️ Fitur **ubah / hapus** data buku dan data anggota
- [ ] 🔐 **Login** petugas & anggota (biar cuma petugas yang bisa nambah / ubah buku)
- [ ] 🖼️ Tampilan **GUI (Tkinter)** atau **web (Flask / Streamlit)**

---

## 👥 Tim Kami

<div align="center">

**Kelompok 4 · KOM B2'26**

| 👤 Nama | 🆔 NIM |
|---------|:------:|
| Hesekiel Sihite | 261712083 |
| Muhammad Fikrie Akbar Siregar | 261712078 |
| Hanna Lashriya Pardosi | 261712080 |
| Siti Keisya Kamila | 261712075 |
| Zefanya Jordan Ginting | 261712077 |
| Albany Irzaqi Manaf | 261712087 |

</div>

### 🙏 Terima Kasih Banyak Kepada

- **Bapak Ade Maulana, S.Kom., M.T.I.** – dosen pengampu mata kuliah Dasar Pemrograman
- **Geraldo Stevansius Sitorus** – asisten laboratorium yang udah sabar ngebimbing kami

<details>
<summary>📚 <b>Referensi yang kami pakai di makalah</b></summary>
<br/>

- Budianto, L., Setiawan, S., & Retnaningdyah, P. (2026). *Digital literacy practices and Sustainable Development Goals 4: Experiences of international students in Indonesian higher education.* Journal of Current Studies in SDGs, 2(4), 231.
- Duda, M., dkk. (2021). *Teaching Python for data science: Collaborative development of a modular & interactive curriculum.* Journal of Open Source Education, 4(46), 138.
- Leo, Y. L., Sudarmaji, & Irawan, D. (2021). *Perancangan sistem informasi peminjaman dan pengembalian buku perpustakaan pada SMA Muhammadiyah 1 Bandar Sribhawono berbasis web menggunakan metode RAD.* Jurnal Mahasiswa Ilmu Komputer, 2(2), 233–241.
- Otahanov, N. A. (2022). *Classification of Python language modules.* Indonesian Journal of Innovation Studies, 19.
- Pratiwi, A. I., Muin, A. A., & Musdar, I. A. (2025). *Perancangan sistem informasi peminjaman dan pengembalian buku perpustakaan menggunakan barcode untuk mendukung peningkatan literasi siswa.* JUPSIM, 4(3), 63–77.
- Purwaningtyas, E., & Jatmiko, A. R. (2024). *Pengujian black box website perpustakaan Universitas Merdeka Malang berbasis graph based testing.* Computing Insight, 6(1), 9–17.
- Saputri, A. S., & Fitriawati, M. (2017). *Sistem informasi perpustakaan pada SMP Negeri 52 Bandung.* JAMIKA, 7(2), 21–30.
- Wulandari, E. (2020). *Sistem informasi peminjaman dan pengembalian buku pada Perpustakaan Nagari Saning Bakar berbasis web.* IJTIS, 1(2), 37–42.
- Yuliati, D., & Ulinnuha, N. (2025). *Basic Python programming training to enhance digital literacy among students at SMA Wachid Hasyim 2 Sidoarjo.* JPMM, 9(1), 71–83.

</details>

---

<div align="center">

> *"Ilmu pengetahuan tumbuh ketika dibagikan, bukan disimpan. Mari terus berbagi literasi."* 📖

Kalau project ini bermanfaat atau bikin kamu senyum dikit, jangan lupa kasih ⭐ ya!

Dibuat dengan ☕, 🐍, dan sedikit begadang oleh **Kelompok 4** 💙

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:10b981,50:2563eb,100:1e3a8a&height=120&section=footer" width="100%" alt="footer"/>

</div>
