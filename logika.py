def konversi_nilai(nilai_huruf: str) -> float:
    """
    Mengonversi nilai huruf mutu menjadi bobot angka (skala 4.00).
    Dipanggil pada tahap perhitungan IPS dan IPK di flowchart.
    Mengembalikan -1.0 jika input tidak valid.
    """
    if not isinstance(nilai_huruf, str):
        return -1.0

    # Bersihkan spasi dan ubah ke huruf kapital agar 'a' atau ' b+ ' tetap terbaca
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
# CONTOH PENGGUNAAN SESUAI ALUR FLOWCHART (UNTUK UJI COBA MANDIRI)
# =====================================================================
if __name__ == "__main__":
    # 1. Uji coba konversi_nilai() (Alur Menu 1: Hitung IPS)
    bobot_1 = konversi_nilai("A")     # Output: 4.0
    bobot_2 = konversi_nilai("b+")    # Output: 3.5
    bobot_invalid = konversi_nilai("Z")  # Output: -1.0

    print(f"Bobot A  : {bobot_1}")
    print(f"Bobot b+ : {bobot_2}")
    print(f"Bobot Z  : {bobot_invalid}")

    # 2. Simulasi hitung IPS sederhana (3 SKS nilai A, 2 SKS nilai B+)
    total_mutu = (3 * bobot_1) + (2 * bobot_2)
    total_sks = 3 + 2
    hasil_ips = round(total_mutu / total_sks, 2)

    # 3. Uji coba tentukan_status_ipk(hasil) sebelum output ditampilkan
    predikat = tentukan_status_ipk(hasil_ips)
    print(f"\nSkor Akhir IPS : {hasil_ips}")
    print(f"Predikat       : {predikat}")