# 🎓 KalkuIPK: Kalkulator & Simulasi Target IPK

Aplikasi berbasis web menggunakan Python dan Streamlit untuk menghitung Indeks Prestasi Semester (IPS), IPK Kumulatif, serta mensimulasikan target IPK beserta rekomendasi kombinasi nilai mata kuliah secara rekursif.

## 🌐 Link Aplikasi Live
Akses aplikasi secara langsung melalui Streamlit Community Cloud:
👉 **[Buka Aplikasi KalkuIPK](https://kalkulator-target-ipk-r82fu8wzst4qjcbijuh3py.streamlit.app/)**

## 🚀 Fitur Utama
1. **Hitung IPS:** Input mata kuliah wajib/pilihan, jumlah SKS, dan nilai huruf untuk melihat rekap mutu serta predikat akademik.
2. **Hitung IPK Kumulatif:** Menggabungkan riwayat IPK & SKS sebelumnya dengan perolehan semester berjalan.
3. **Simulasi Target IPK:** Menghitung minimal IP semester depan yang dibutuhkan dan memberikan hingga 3 opsi kombinasi nilai menggunakan algoritma rekursif.

## 👥 Pembagian Peran Tim (Kelompok 24)
* **Muhammad Thalhah Hasan:** Analis, Perancang Alur, `konversi_nilai()`, & `tentukan_status_ipk()`
* **Muhammad Abidzar:** Pengembang Logika Inti (`class MataKuliah`, `class Mahasiswa`, `hitung_ip_minimal()`, & `cari_kombinasi_nilai()`)
*  **Zulfa Zamain:** Pengembang Antarmuka (`app.py`) & Deployment Streamlit Cloud
* **Muhammad Ariiq Ghibran:** Penguji, Dokumentasi (`README.md`), `class MataKuliahPilihan`, & `buat_rekap()`

## 💻 Cara Menjalankan di Lokal
```bash
pip install -r requirements.txt
python -m streamlit run app.py
