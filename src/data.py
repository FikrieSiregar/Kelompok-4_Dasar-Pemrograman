# Modul 1: Data Awal dan Konstanta Perpustakaan (SDGs 4)

# Format setiap buku: [kode, judul, penulis, kategori, status, peminjam, durasi]
daftar_buku = [
    ["TI01", "Algoritma & Pemrograman", "Rinaldi Munir", "Teknik Informatika", "TERSEDIA", "-", 0],
    ["TI02", "Basis Data", "Fathansyah", "Teknik Informatika", "TERSEDIA", "-", 0],
    ["TI03", "Rekayasa Perangkat Lunak", "Rosa & Shalahuddin", "Teknik Informatika", "DIPINJAM", "Alya Putri", 5],
    ["TI04", "Computer Networks", "Andrew Tanenbaum", "Teknik Informatika", "TERSEDIA", "-", 0],
    ["TI05", "Operating System Concepts", "A. Silberschatz", "Teknik Informatika", "TERSEDIA", "-", 0],
    ["TI06", "Introduction to Algorithms", "Thomas H. Cormen", "Teknik Informatika", "TERSEDIA", "-", 0],
    ["TK01", "Python Crash Course", "Eric Matthes", "Teknologi", "DIPINJAM", "Raka Pratama", 7],
    ["TK02", "Pengantar Teknologi Informasi", "Abdul Kadir", "Teknologi", "TERSEDIA", "-", 0],
    ["LT01", "Digital Minimalism", "Cal Newport", "Literasi", "TERSEDIA", "-", 0],
    ["LT02", "Laskar Pelangi", "Andrea Hirata", "Literasi", "TERSEDIA", "-", 0],
    ["ED01", "Pedagogi Kaum Tertindas", "Paulo Freire", "Pendidikan", "TERSEDIA", "-", 0],
    ["SN01", "Kalkulus Jilid 1", "Edwin J. Purcell", "Sains", "DIPINJAM", "Budi Santoso", 4],
    ["SN02", "Kosmos", "Carl Sagan", "Sains", "TERSEDIA", "-", 0],
    ["BH01", "English Grammar in Use", "Raymond Murphy", "Bahasa", "TERSEDIA", "-", 0],
    ["PD01", "Atomic Habits", "James Clear", "Pengembangan Diri", "TERSEDIA", "-", 0]
]

# Format setiap riwayat: [kode, judul, peminjam, durasi_rencana, durasi_aktual, status_kembali, denda]
riwayat_peminjaman = [
    ["TI03", "Rekayasa Perangkat Lunak", "Alya Putri", 5, 0, "Sedang Dipinjam", 0],
    ["TK01", "Python Crash Course", "Raka Pratama", 7, 0, "Sedang Dipinjam", 0],
    ["SN01", "Kalkulus Jilid 1", "Budi Santoso", 4, 0, "Sedang Dipinjam", 0]
]

# Daftar kategori standar untuk memudahkan saat tambah buku baru
kategori_pilihan = [
    "Teknik Informatika",
    "Teknologi",
    "Literasi",
    "Pendidikan",
    "Sains",
    "Bahasa",
    "Pengembangan Diri"
]

# Kutipan edukasi bertema SDGs 4 (Pendidikan Berkualitas)
daftar_kutipan = [
    "Pendidikan adalah senjata paling ampuh untuk mengubah dunia. - Nelson Mandela",
    "Membaca adalah jembatan menuju pendidikan berkualitas bagi semua kalangan. (SDGs 4)",
    "Ilmu pengetahuan tumbuh ketika dibagikan, bukan disimpan. Mari terus berbagi literasi.",
    "Setiap buku yang dibaca hari ini adalah investasi untuk masa depan yang lebih inklusif."
]

DENDA_PER_HARI = 1000
DURASI_MAKSIMAL = 7
