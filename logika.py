# logika.py

# =====================================================================
# BAGIAN 1: ANGGOTA 1 (Muhammad Thalhah Hasan)
# =====================================================================
def konversi_nilai(nilai_huruf: str) -> float:
    """
    Mengonversi nilai huruf mutu menjadi bobot angka (skala 4.00).
    Dipanggil pada tahap perhitungan IPS dan IPK di flowchart.
    Mengembalikan -1.0 jika input tidak valid.
    """
    if not isinstance(nilai_huruf, str):
        return -1.0

    huruf = nilai_huruf.strip().upper()

    skala_nilai = {
        "A": 4.00,
        "A-": 3.75,
        "B+": 3.50,
        "B": 3.00,
        "C+": 2.50,
        "C": 2.00,
        "D": 1.00,
        "E": 0.00
    }

    return skala_nilai.get(huruf, -1.0)


def tentukan_status_ipk(hasil: float) -> str:
    """
    Menentukan predikat akademik berdasarkan skor akhir IP/IPK.
    Dipanggil setelah proses hitung IPS atau IPK selesai di flowchart.
    """
    if not isinstance(hasil, (int, float)) or hasil < 0.0 or hasil > 4.00:
        return "Skor Tidak Valid"

    if hasil >= 3.51:
        return "Dengan Pujian (Cumlaude)"
    elif hasil >= 3.01:
        return "Sangat Memuaskan"
    elif hasil >= 2.76:
        return "Memuaskan"
    else:
        return "Cukup / Perlu Peningkatan"


# =====================================================================
# BAGIAN 2: ANGGOTA 2 (Muhammad Abidzar - Pengembang Logika)
# =====================================================================

# Membuat class (cetakan objek) untuk merepresentasikan 1 mata kuliah
class MataKuliah:
    """Representasi satu mata kuliah beserta perhitungan poin mutunya."""

    # Konstruktor: otomatis jalan saat objek MataKuliah baru dibuat
    def __init__(self, nama, sks, nilai_huruf):
        # Menyimpan nama matkul ke dalam atribut objek itu sendiri
        self.nama = nama
        # Mengubah SKS jadi bilangan bulat (integer) supaya aman dipakai berhitung
        self.sks = int(sks)
        # Hapus spasi berlebih & ubah huruf jadi kapital (misal " b+ " -> "B+")
        self.nilai_huruf = nilai_huruf.strip().upper()
        # Panggil fungsi milik Anggota 1 untuk ubah huruf ke angka (misal "A" -> 4.00)
        self.bobot = konversi_nilai(self.nilai_huruf)

    # Method (fungsi di dalam class) untuk menghitung poin mutu matkul ini
    def hitung_mutu(self):
        """Menghitung poin mutu (SKS x bobot)."""
        # Cek apakah bobot negatif (tanda nilai huruf tadi tidak valid)
        if self.bobot < 0:
            # Kalau tidak valid, poin mutunya dianggap 0.0 agar tidak merusak hitungan
            return 0.0
        # Rumus poin mutu = SKS dikali bobot nilai (misal 3 x 4.00 = 12.0)
        return self.sks * self.bobot


# Class utama untuk menyimpan data mahasiswa & hitung IPS/IPK
class Mahasiswa:
    """Mengelola daftar mata kuliah dan menghitung IP Semester serta IPK Kumulatif."""

    # Konstruktor dengan nilai bawaan (default) kalau argumen dikosongkan
    def __init__(self, nama="Mahasiswa", ipk_lama=0.0, sks_lama=0):
        # Menyimpan nama mahasiswa
        self.nama = nama
        # Pastikan IPK sebelumnya bertipe angka desimal (float)
        self.ipk_lama = float(ipk_lama)
        # Pastikan total SKS sebelumnya bertipe bilangan bulat (int)
        self.sks_lama = int(sks_lama)
        # Menyiapkan list kosong untuk menampung objek-objek MataKuliah semester ini
        self.daftar_matkul = []

    # Method untuk memasukkan 1 objek MataKuliah ke daftar_matkul
    def tambah_matkul(self, matkul):
        """Menambahkan objek MataKuliah ke dalam daftar semester ini."""
        # Filter validasi: hanya terima matkul kalau nilai hurufnya valid (bukan -1.0)
        if matkul.bobot >= 0:
            # Tambahkan objek matkul ke bagian akhir list daftar_matkul
            self.daftar_matkul.append(matkul)

    # Method untuk menghitung IP Semester saja (Menu 1)
    def hitung_ips(self):
        """Menghitung IP Semester (Menu 1)."""
        # Kalau list daftar_matkul masih kosong (belum ada matkul diinput)
        if not self.daftar_matkul:
            # Langsung kembalikan 0.0 supaya tidak terjadi error pembagian nol
            return 0.0

        # Loop tiap matkul di list, hitung mutunya, lalu jumlahkan semua
        total_mutu = sum(mk.hitung_mutu() for mk in self.daftar_matkul)
        # Loop tiap matkul di list, ambil SKS-nya, lalu jumlahkan semua
        total_sks = sum(mk.sks for mk in self.daftar_matkul)

        # Pengaman tambahan: kalau total SKS kebetulan bernilai 0
        if total_sks == 0:
            # Hindari ZeroDivisionError (error bagi nol) dengan mengembalikan 0.0
            return 0.0
        # Bagi total mutu dengan total SKS, lalu bulatkan 2 angka di belakang koma
        return round(total_mutu / total_sks, 2)

    # Method untuk menghitung IPK gabungan dari semester lalu + semester ini (Menu 2)
    def hitung_ipk(self):
        """Menghitung IPK Kumulatif dari data lama + semester baru (Menu 2)."""
        # Rekonstruksi total mutu sebelumnya: IPK lama x SKS lama
        mutu_lama = self.ipk_lama * self.sks_lama
        # Jumlahkan seluruh poin mutu dari matkul semester ini
        mutu_baru = sum(mk.hitung_mutu() for mk in self.daftar_matkul)
        # Jumlahkan seluruh SKS dari matkul semester ini
        sks_baru = sum(mk.sks for mk in self.daftar_matkul)

        # Gabungkan SKS lama dan SKS baru jadi total SKS keseluruhan
        total_sks_kumulatif = self.sks_lama + sks_baru
        # Pengaman agar tidak terjadi pembagian dengan nol
        if total_sks_kumulatif == 0:
            # Kalau total SKS masih 0, langsung kembalikan 0.0
            return 0.0
        # (Mutu lama + mutu baru) / total SKS, dibulatkan 2 desimal
        return round((mutu_lama + mutu_baru) / total_sks_kumulatif, 2)


# Fungsi mandiri (di luar class) untuk simulasi target IPK (Menu 3)
def hitung_ip_minimal(ipk_saat_ini, sks_ditempuh, sks_rencana, target_ipk):
    """Menghitung minimal IP semester depan untuk mencapai target IPK (Menu 3)."""
    # Cek apakah kedua IPK ada di luar rentang wajar 0.00 - 4.00
    if not (0.0 <= ipk_saat_ini <= 4.0) or not (0.0 <= target_ipk <= 4.0):
        # Kembalikan 3 data (tuple): (nilai, status berhasil, pesan error)
        return None, False, "IPK saat ini dan Target IPK harus di antara 0.00 - 4.00."
    # Cek apakah SKS rencana semester depan bernilai 0 atau negatif
    if sks_rencana <= 0:
        # Hentikan fungsi & kirim pesan peringatan
        return None, False, "SKS rencana semester depan harus lebih dari 0."

    # Total SKS nanti setelah semester depan selesai
    total_sks_akhir = sks_ditempuh + sks_rencana
    # Kurangi target mutu akhir dengan mutu yang sudah dimiliki sekarang
    mutu_dibutuhkan = (target_ipk * total_sks_akhir) - (ipk_saat_ini * sks_ditempuh)
    # Bagi kekurangan mutu dengan SKS semester depan & bulatkan 2 desimal
    ip_minimal = round(mutu_dibutuhkan / sks_rencana, 2)

    # Cek apakah target masih mungkin dikejar (tidak melebihi nilai maksimal 4.00)
    if ip_minimal <= 4.00:
        # Kalau target sudah terlampaui (hasil minus), tampilkan 0.0 saja agar tidak aneh
        hasil_ip = max(0.0, ip_minimal)
        # Kembalikan IP minimal, True (bisa), dan pesan sukses (2 desimal)
        return hasil_ip, True, f"Target mungkin dicapai! Minimal IP semester depan: {hasil_ip:.2f}"
    # Masuk ke sini jika IP minimal yang dibutuhkan lebih dari 4.00
    else:
        # Kembalikan angka hitungan, False (mustahil), dan pesan gagal
        return ip_minimal, False, f"Target tidak mungkin dicapai (butuh IP {ip_minimal:.2f} > 4.00)"


# Fungsi pencari kombinasi nilai huruf memakai rekursi & backtracking
def cari_kombinasi_nilai(daftar_matkul_rencana, ip_minimal):
    """Mencari contoh kombinasi nilai huruf secara rekursif agar IP >= ip_minimal."""
    # Validasi awal: hentikan jika target invalid, > 4.0, atau daftar matkul kosong
    if ip_minimal is None or ip_minimal > 4.0 or not daftar_matkul_rencana:
        # Kembalikan list kosong (tidak ada kombinasi yang dicari)
        return []

    # Daftar pilihan pasangan (huruf mutu, bobot angka) yang akan dicoba satu per satu
    opsi_nilai = [
        # Dicoba paling awal agar ketemu kombinasi paling ringan/rendah dulu
        ("C", 2.00),
        # Opsi nilai C+ dengan bobot 2.50
        ("C+", 2.50),
        # Opsi nilai B dengan bobot 3.00
        ("B", 3.00),
        # Opsi nilai B+ dengan bobot 3.50
        ("B+", 3.50),
        # Opsi nilai A- dengan bobot 3.75
        ("A-", 3.75),
        # Opsi tertinggi A dengan bobot 4.00
        ("A", 4.00),
    ]

    # Jumlahkan SKS dari semua dictionary matkul di daftar rencana
    total_sks = sum(m["sks"] for m in daftar_matkul_rencana)
    # Pengaman: kalau total SKS daftar rencana ternyata 0
    if total_sks == 0:
        # Langsung kembalikan list kosong
        return []

    # Ubah target IP minimal menjadi target total poin mutu yang harus ditembus
    target_mutu = ip_minimal * total_sks
    # List penampung final yang nantinya berisi maksimal 3 contoh kombinasi valid
    hasil_kombinasi = []

    # Fungsi di dalam fungsi (nested function) yang memanggil dirinya sendiri
    def rekursif(index, kombinasi_sementara, mutu_sementara):
        # Base case 1: kalau sudah terkumpul 3 kombinasi yang lolos
        if len(hasil_kombinasi) >= 3:
            # Hentikan pencarian supaya program cepat selesai
            return

        # Base case 2: index sudah sampai ujung (semua matkul sudah dapat nilai)
        if index == len(daftar_matkul_rencana):
            # Cek apakah total mutu dari kombinasi ini memenuhi atau melampaui target
            if mutu_sementara >= target_mutu:
                # Simpan SALINAN list-nya (pakai list() agar nanti tidak ikut terhapus saat pop())
                hasil_kombinasi.append(list(kombinasi_sementara))
            # Kembali ke tahap sebelumnya untuk mencari opsi lain
            return

        # --- OPTIMASI PRUNING (Memangkas cabang pencarian yang pasti gagal) ---
        # Hitung total SKS matkul yang belum dinilai (dari index sampai akhir)
        sisa_sks = sum(m["sks"] for m in daftar_matkul_rencana[index:])
        # Bahkan jika sisa matkul dapat A (4.00) semua tapi masih kurang dari target_mutu
        if mutu_sementara + (sisa_sks * 4.00) < target_mutu:
            # Langsung berhenti di cabang ini tanpa membuang waktu mencoba huruf lain
            return

        # --- RECURSIVE STEP (Langkah rekursif) ---
        # Ambil dictionary mata kuliah pada posisi index saat ini
        matkul_ini = daftar_matkul_rencana[index]
        # Ulangi untuk setiap pasangan (huruf, bobot) dari C sampai A
        for huruf, bobot in opsi_nilai:
            # Masukkan sementara tebakan nilai matkul ini dalam bentuk dictionary
            kombinasi_sementara.append({
                # Salin nama matkul saat ini
                "nama": matkul_ini["nama"],
                # Salin SKS matkul saat ini
                "sks": matkul_ini["sks"],
                # Tempelkan huruf nilai yang sedang diuji coba
                "nilai": huruf
            })
            # Panggil diri sendiri untuk lanjut ke matkul berikutnya (index + 1) sambil menambah mutu
            rekursif(index + 1, kombinasi_sementara, mutu_sementara + (matkul_ini["sks"] * bobot))
            # BACKTRACKING: hapus tebakan terakhir setelah selesai dieksplorasi, agar loop bisa isi huruf berikutnya di posisi yang sama
            kombinasi_sementara.pop()

    # Mulai menjalankan fungsi rekursif dari matkul ke-0, kombinasi kosong [], dan mutu awal 0.0
    rekursif(0, [], 0.0)
    # Kembalikan daftar (maksimal 3) kombinasi nilai yang berhasil ditemukan
    return hasil_kombinasi

# =====================================================================
# BAGIAN 4: ANGGOTA 4 (Muhammad Ariiq Ghibran - Penguji & Dokumentasi)
# =====================================================================
class MataKuliahPilihan(MataKuliah):
    """Subclass (inheritance) dari MataKuliah untuk mata kuliah pilihan/peminatan."""
    def __init__(self, nama, sks, nilai_huruf, kategori="Pilihan"):
        # Mewarisi atribut dan inisialisasi dari class induk (MataKuliah)
        super().__init__(nama, sks, nilai_huruf)
        # Menambahkan atribut khusus kategori mata kuliah
        self.kategori = kategori

    def info_matkul(self):
        """Mengembalikan informasi ringkas mata kuliah beserta label kategorinya."""
        return f"{self.nama} [{self.kategori}] - {self.sks} SKS ({self.nilai_huruf})"


def buat_rekap(mahasiswa):
    """Menyusun ringkasan rekapitulasi lengkap dari objek Mahasiswa."""
    ips = mahasiswa.hitung_ips()
    ipk = mahasiswa.hitung_ipk()
    total_sks_baru = sum(mk.sks for mk in mahasiswa.daftar_matkul)

    # Kembalikan hasil rekap dalam bentuk dictionary agar mudah ditampilkan di UI
    return {
        "nama": mahasiswa.nama,
        "jumlah_matkul": len(mahasiswa.daftar_matkul),
        "total_sks_semester": total_sks_baru,
        "ips": ips,
        "predikat_ips": tentukan_status_ipk(ips),
        "ipk_kumulatif": ipk,
        "predikat_ipk": tentukan_status_ipk(ipk)
    }


# =====================================================================
# UJI COBA MANDIRI (Dijalankan hanya jika file logika.py dieksekusi langsung)
# =====================================================================
if __name__ == "__main__":
    # Tes fungsi konversi nilai (Thalhah)
    print("Bobot A  :", konversi_nilai("A"))
    print("Bobot b+ :", konversi_nilai("b+"))
    print("Bobot Z  :", konversi_nilai("Z"))

    # Tes Class MataKuliah & Mahasiswa (Abidzar)
    mhs = Mahasiswa("Abidzar", ipk_lama=3.40, sks_lama=20)
    mhs.tambah_matkul(MataKuliah("Algoritma", 3, "A"))
    mhs.tambah_matkul(MataKuliah("Basis Data", 3, "B+"))

    ips = mhs.hitung_ips()
    ipk = mhs.hitung_ipk()
    print(f"\nIPS Semester Ini : {ips} ({tentukan_status_ipk(ips)})")
    print(f"IPK Kumulatif    : {ipk} ({tentukan_status_ipk(ipk)})")

    # Tes Simulasi & Rekursif (Abidzar)
    ip_min, bisa, pesan = hitung_ip_minimal(3.40, 20, 18, 3.60)
    print(f"Simulasi Target  : {pesan}")

    matkul_depan = [
        {"nama": "Struktur Data", "sks": 3},
        {"nama": "Jaringan", "sks": 3},
        {"nama": "Pemrograman Web", "sks": 3},
    ]
    rekomendasi = cari_kombinasi_nilai(matkul_depan, ip_min)
    print("Contoh Kombinasi :", rekomendasi[0] if rekomendasi else "Tidak ada")