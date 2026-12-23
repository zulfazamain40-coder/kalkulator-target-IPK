# 🎓 KalkuIPK — Kalkulator & Simulasi Target IPK

Aplikasi berbasis web menggunakan **Python** dan **Streamlit** untuk menghitung Indeks Prestasi Semester (IPS), Indeks Prestasi Kumulatif (IPK), serta menyimulasikan strategi target IPK semester depan beserta rekomendasi kombinasi nilai mata kuliah.

**Demo Aplikasi Live:** [https://kalkulator-target-ipk-r82fu8wzst4qjcbijuh3py.streamlit.app](https://kalkulator-target-ipk-r82fu8wzst4qjcbijuh3py.streamlit.app)

---

## 👥 Anggota Kelompok 24

Proyek Tugas Akhir Mata Kuliah **Dasar-Dasar Pemrograman (DDP)** — Teknik Informatika, STT Terpadu Nurul Fikri (2026):

| No | Nama Anggota | Peran & Tanggung Jawab |
| :--- | :--- | :--- |
| 1 | **Muhammad Thalhah Hasan** | Flowchart alur program, fungsi `konversi_nilai()`, dan `tentukan_status_ipk()` |
| 2 | **Muhammad Abidzar** | Logika OOP (`MataKuliah`, `Mahasiswa`), `hitung_ip_minimal()`, dan rekursif `cari_kombinasi_nilai()` |
| 3 | **Zulfa Zamain** | Antarmuka web Streamlit (`app.py`), `st.session_state`, dan deployment GitHub & Streamlit Cloud |
| 4 | **Muhammad Ariiq Ghibran** | OOP Inheritance (`MataKuliahPilihan`), fungsi `buat_rekap()`, pengujian 5 skenario, dan dokumentasi |

---

## ✨ Fitur Utama

- **📊 Hitung IP Semester (IPS):** Input mata kuliah wajib/pilihan, konversi nilai huruf (`A`–`E`), perhitungan poin mutu (`SKS × Bobot`), dan penentuan predikat otomatis.
- **📈 Hitung IPK Kumulatif:** Menggabungkan riwayat IPK dan SKS sebelumnya dengan nilai mata kuliah semester berjalan.
- **🎯 Simulasi Target IPK:** Menghitung minimal IP semester depan untuk mencapai target IPK serta menampilkan hingga 3 opsi rekomendasi kombinasi nilai secara rekursif.

---

## 📂 Struktur File

- `app.py` — Kode antarmuka pengguna (UI) berbasis Streamlit
- `logika.py` — Modul logika perhitungan, OOP, simulasi target, dan algoritma rekursif
- `requirements.txt` — Daftar dependensi library (`streamlit`)
- `.gitignore` — Pengecualian file cache lokal (`__pycache__`, `.venv`)
- `README.md` — Dokumentasi proyek

---

## 🚀 Cara Menjalankan di Komputer Lokal

1. Clone repositori:
   `git clone [https://github.com/zulfazamain40-coder/kalkulator-target-IPK.git](https://github.com/zulfazamain40-coder/kalkulator-target-IPK.git)`
2. Masuk ke folder proyek:
   `cd kalkulator-target-IPK`
3. Install library yang dibutuhkan:
   `pip install -r requirements.txt`
4. Jalankan aplikasi:
   `streamlit run app.py`