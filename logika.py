def konversi_nilai(huruf):
    """Mengembalikan (bobot, keterangan) dari nilai huruf."""
    huruf = huruf.strip().upper()

    if huruf == "A":
        bobot = 4.00
        keterangan = "Cumlaude"
    elif huruf == "A-":
        bobot = 3.75
        keterangan = "Sangat Baik"
    elif huruf == "B+":
        bobot = 3.50
        keterangan = "Baik Sekali"
    elif huruf == "B":
        bobot = 3.00
        keterangan = "Baik"
    elif huruf == "C+":
        bobot = 2.50
        keterangan = "Cukup Baik"
    elif huruf == "C":
        bobot = 2.00
        keterangan = "Cukup"
    elif huruf == "D":
        bobot = 1.00
        keterangan = "Kurang"
    elif huruf == "E":
        bobot = 0.00
        keterangan = "Gagal / Tidak Lulus"
    else:
        return None, "Nilai huruf tidak valid"

    return bobot, keterangan


def hitung_ipk(daftar_matkul):
    """
    daftar_matkul: list of (nama_matkul, sks, nilai_huruf)
    IPK = total(bobot x SKS) / total SKS
    """
    total_sks = 0
    total_mutu = 0.0

    for nama, sks, huruf in daftar_matkul:
        bobot, ket = konversi_nilai(huruf)
        if bobot is None:
            print(f"Peringatan: nilai '{huruf}' pada {nama} dilewati.")
        else:
            total_sks += sks
            total_mutu += bobot * sks

    if total_sks > 0:
        return total_mutu / total_sks
    else:
        return 0.0


if __name__ == "__main__":
    # Konversi satu nilai
    nilai = input("Masukkan nilai huruf (A, A-, B+, B, C+, C, D, E): ")
    bobot, ket = konversi_nilai(nilai)

    if bobot is None:
        print("Nilai yang dimasukkan tidak valid.")
    else:
        print(f"Nilai {nilai.upper()} -> bobot {bobot:.2f} ({ket})")

    # Hitung IPK
    print("\n--- Hitung IPK ---")
    matkul = [
        ("Algoritma",       3, "A"),
        ("Basis Data",      3, "B+"),
        ("Statistika",      2, "A-"),
        ("Jaringan",        3, "C+"),
        ("Pemrograman Web", 3, "B"),
    ]

    for nama, sks, huruf in matkul:
        bobot, ket = konversi_nilai(huruf)
        print(f"{nama:<18} {sks} SKS  {huruf:<3} {bobot:.2f}  {ket}")

    print(f"\nIPK: {hitung_ipk(matkul):.2f}")