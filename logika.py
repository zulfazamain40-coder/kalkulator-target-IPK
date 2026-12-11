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
class MataKuliah:
    """Representasi satu mata kuliah beserta perhitungan poin mutunya."""
    def __init__(self, nama, sks, nilai_huruf):
        self.nama = nama
        self.sks = int(sks)
        self.nilai_huruf = nilai_huruf.strip().upper()
        self.bobot = konversi_nilai(self.nilai_huruf)

    def hitung_mutu(self):
        """Menghitung poin mutu (SKS x bobot)."""
        if self.bobot < 0:
            return 0.0
        return self.sks * self.bobot


class Mahasiswa:
    """Mengelola daftar mata kuliah dan menghitung IP Semester serta IPK Kumulatif."""
    def __init__(self, nama="Mahasiswa", ipk_lama=0.0, sks_lama=0):
        self.nama = nama
        self.ipk_lama = float(ipk_lama)
        self.sks_lama = int(sks_lama)
        self.daftar_matkul = []

    def tambah_matkul(self, matkul):
        """Menambahkan objek MataKuliah ke dalam daftar semester ini."""
        if matkul.bobot >= 0:
            self.daftar_matkul.append(matkul)

    def hitung_ips(self):
        """Menghitung IP Semester (Menu 1)."""
        if not self.daftar_matkul:
            return 0.0

        total_mutu = sum(mk.hitung_mutu() for mk in self.daftar_matkul)
        total_sks = sum(mk.sks for mk in self.daftar_matkul)

        if total_sks == 0:
            return 0.0
        return round(total_mutu / total_sks, 2)

    def hitung_ipk(self):
        """Menghitung IPK Kumulatif dari data lama + semester baru (Menu 2)."""
        mutu_lama = self.ipk_lama * self.sks_lama
        mutu_baru = sum(mk.hitung_mutu() for mk in self.daftar_matkul)
        sks_baru = sum(mk.sks for mk in self.daftar_matkul)

        total_sks_kumulatif = self.sks_lama + sks_baru
        if total_sks_kumulatif == 0:
            return 0.0
        return round((mutu_lama + mutu_baru) / total_sks_kumulatif, 2)


# --- Rata kiri (di luar class Mahasiswa) ---
def hitung_ip_minimal(ipk_saat_ini, sks_ditempuh, sks_rencana, target_ipk):
    """Menghitung minimal IP semester depan untuk mencapai target IPK (Menu 3)."""
    if not (0.0 <= ipk_saat_ini <= 4.0) or not (0.0 <= target_ipk <= 4.0):
        return None, False, "IPK saat ini dan Target IPK harus di antara 0.00 - 4.00."
    if sks_rencana <= 0:
        return None, False, "SKS rencana semester depan harus lebih dari 0."

    total_sks_akhir = sks_ditempuh + sks_rencana
    mutu_dibutuhkan = (target_ipk * total_sks_akhir) - (ipk_saat_ini * sks_ditempuh)
    ip_minimal = round(mutu_dibutuhkan / sks_rencana, 2)

    if ip_minimal <= 4.00:
        hasil_ip = max(0.0, ip_minimal)
        return hasil_ip, True, f"Target mungkin dicapai! Minimal IP semester depan: {hasil_ip:.2f}"
    else:
        return ip_minimal, False, f"Target tidak mungkin dicapai (butuh IP {ip_minimal:.2f} > 4.00)"


# --- Rata kiri (di luar class Mahasiswa) ---
def cari_kombinasi_nilai(daftar_matkul_rencana, ip_minimal):
    """Mencari contoh kombinasi nilai huruf secara rekursif agar IP >= ip_minimal."""
    if ip_minimal is None or ip_minimal > 4.0 or not daftar_matkul_rencana:
        return []

    opsi_nilai = [
        ("C", 2.00),
        ("C+", 2.50),
        ("B", 3.00),
        ("B+", 3.50),
        ("A-", 3.75),
        ("A", 4.00),
    ]

    total_sks = sum(m["sks"] for m in daftar_matkul_rencana)
    if total_sks == 0:
        return []

    target_mutu = ip_minimal * total_sks
    hasil_kombinasi = []

    def rekursif(index, kombinasi_sementara, mutu_sementara):
        if len(hasil_kombinasi) >= 3:
            return

        if index == len(daftar_matkul_rencana):
            if mutu_sementara >= target_mutu:
                hasil_kombinasi.append(list(kombinasi_sementara))
            return

        sisa_sks = sum(m["sks"] for m in daftar_matkul_rencana[index:])
        if mutu_sementara + (sisa_sks * 4.00) < target_mutu:
            return

        matkul_ini = daftar_matkul_rencana[index]
        for huruf, bobot in opsi_nilai:
            kombinasi_sementara.append({
                "nama": matkul_ini["nama"],
                "sks": matkul_ini["sks"],
                "nilai": huruf
            })
            rekursif(index + 1, kombinasi_sementara, mutu_sementara + (matkul_ini["sks"] * bobot))
            kombinasi_sementara.pop()

    rekursif(0, [], 0.0)
    return hasil_kombinasi

    # =====================================================================
# BAGIAN 4: ANGGOTA 4 (Muhammad Ariiq Ghibran - Penguji & Dokumentasi)
# =====================================================================
class MataKuliahPilihan(MataKuliah):
    """Subclass (inheritance) dari MataKuliah untuk mata kuliah pilihan/peminatan."""
    def __init__(self, nama, sks, nilai_huruf, kategori="Pilihan"):
        super().__init__(nama, sks, nilai_huruf)
        self.kategori = kategori

    def info_matkul(self):
        return f"{self.nama} [{self.kategori}] - {self.sks} SKS ({self.nilai_huruf})"


def buat_rekap(mahasiswa):
    """Menyusun ringkasan rekapitulasi lengkap dari objek Mahasiswa."""
    ips = mahasiswa.hitung_ips()
    ipk = mahasiswa.hitung_ipk()
    total_sks_baru = sum(mk.sks for mk in mahasiswa.daftar_matkul)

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
# UJI COBA MANDIRI (DI PALING BAWAH)
# =====================================================================
if __name__ == "__main__":
    # Tes fungsi Thalhah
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