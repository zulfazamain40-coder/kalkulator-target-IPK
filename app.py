import streamlit as st
# Mengimpor seluruh fungsi dan class dari modul logika.py
from logika import (
    konversi_nilai,
    tentukan_status_ipk,
    MataKuliah,
    MataKuliahPilihan,
    Mahasiswa,
    hitung_ip_minimal,
    cari_kombinasi_nilai,
    buat_rekap
)


# =====================================================================
# FUNGSI BANTU ANTARMUKA - ANGGOTA 3 (Zulfa Zamain)
# =====================================================================
def validasi_input(nama_mk, sks, nilai_huruf):
    """Memeriksa kelayakan input form mata kuliah sebelum diproses."""
    nilai_valid = ["A", "A-", "B+", "B", "C+", "C", "D", "E"]
    # Pastikan nama mata kuliah tidak kosong atau hanya berisi spasi
    if not nama_mk or nama_mk.strip() == "":
        return False, "Nama mata kuliah tidak boleh kosong."
    # Pastikan jumlah SKS bernilai positif
    if sks <= 0:
        return False, "SKS harus berupa angka positif lebih dari 0."
    # Pastikan nilai huruf sesuai dengan daftar skala mutu
    if nilai_huruf.upper() not in nilai_valid:
        return False, "Nilai huruf tidak dikenali."
    return True, "Valid"


def render_tabel_markdown(headers, rows):
    """Merender tabel rapi menggunakan Markdown murni tanpa bergantung pada pandas."""
    # Susun baris header dan garis pemisah tabel Markdown
    garis_header = "| " + " | ".join(headers) + " |"
    garis_pemisah = "| " + " | ".join(["---"] * len(headers)) + " |"
    # Ubah setiap baris data menjadi format kolom Markdown
    baris_data = [
        "| " + " | ".join(str(sel) for sel in row) + " |"
        for row in rows
    ]
    # Gabungkan seluruh baris dan tampilkan ke halaman Streamlit
    st.markdown("\n".join([garis_header, garis_pemisah] + baris_data))


def siapkan_tabel_rekap(daftar_matkul_obj):
    """Menyiapkan header dan baris data dari kumpulan objek MataKuliah."""
    headers = ["Mata Kuliah", "Jenis", "SKS", "Nilai Huruf", "Bobot", "Mutu (SKS x Bobot)"]
    rows = []
    for mk in daftar_matkul_obj:
        # Cek apakah objek merupakan turunan MataKuliahPilihan atau MataKuliah biasa
        jenis = mk.kategori if isinstance(mk, MataKuliahPilihan) else "Wajib"
        rows.append([
            mk.nama,
            jenis,
            mk.sks,
            mk.nilai_huruf,
            f"{mk.bobot:.2f}",
            f"{mk.hitung_mutu():.2f}"
        ])
    return headers, rows


# =====================================================================
# KONFIGURASI HALAMAN & SESSION STATE
# =====================================================================
st.set_page_config(page_title="KalkuIPK - Kelompok 24", page_icon="🎓", layout="centered")
st.title("🎓 KalkuIPK: Kalkulator & Simulasi Target IPK")
st.caption("Aplikasi Perhitungan IPS, IPK Kumulatif, dan Simulasi Strategi Nilai Mahasiswa")

# Inisialisasi session_state agar daftar mata kuliah tidak hilang saat tombol diklik
if "daftar_mk" not in st.session_state:
    st.session_state.daftar_mk = []

# Inisialisasi session_state untuk daftar rencana mata kuliah semester depan
if "daftar_mk_rencana" not in st.session_state:
    st.session_state.daftar_mk_rencana = []

# Membagi antarmuka utama menjadi 3 tab fitur
tab1, tab2, tab3 = st.tabs([
    "📊 1. Hitung IPS",
    "📈 2. Hitung IPK Kumulatif",
    "🎯 3. Simulasi Target IPK"
])


# =====================================================================
# TAB 1: HITUNG IP SEMESTER (IPS)
# =====================================================================
with tab1:
    st.subheader("Input Mata Kuliah Semester Ini")
    # Form input dengan clear_on_submit=True agar kolom otomatis bersih setelah disubmit
    with st.form("form_ips", clear_on_submit=True):
        nama_mk = st.text_input("Nama Mata Kuliah", placeholder="Contoh: Dasar-Dasar Pemrograman")
        col1, col2 = st.columns(2)
        sks = col1.number_input("Jumlah SKS", min_value=1, max_value=6, value=3, step=1)
        nilai = col2.selectbox("Nilai Huruf", ["A", "A-", "B+", "B", "C+", "C", "D", "E"])
        is_pilihan = st.checkbox("Mata Kuliah Pilihan / Peminatan")
        submit_mk = st.form_submit_button("Tambah Mata Kuliah")

        if submit_mk:
            # Validasi input terlebih dahulu sebelum membuat objek
            valid, pesan = validasi_input(nama_mk, sks, nilai)
            if valid:
                # Instansiasi objek sesuai jenis mata kuliah (Pilihan vs Wajib)
                if is_pilihan:
                    mk_baru = MataKuliahPilihan(nama_mk.strip(), sks, nilai)
                else:
                    mk_baru = MataKuliah(nama_mk.strip(), sks, nilai)
                # Simpan objek ke dalam session_state
                st.session_state.daftar_mk.append(mk_baru)
                st.success(f"Berhasil menambahkan **{mk_baru.nama}** ({mk_baru.sks} SKS - Nilai {mk_baru.nilai_huruf})")
            else:
                st.error(pesan)

    # Tampilkan tabel rekap dan metrik IPS jika daftar mata kuliah sudah terisi
    if st.session_state.daftar_mk:
        st.markdown("### Rekap Mata Kuliah")
        headers, rows = siapkan_tabel_rekap(st.session_state.daftar_mk)
        render_tabel_markdown(headers, rows)
        st.write("")

        # Hitung IPS menggunakan class Mahasiswa dan fungsi buat_rekap
        mhs_ips = Mahasiswa()
        for mk in st.session_state.daftar_mk:
            mhs_ips.tambah_matkul(mk)

        rekap_ips = buat_rekap(mhs_ips)

        # Tampilkan hasil dalam 3 kolom metrik sejajar
        c1, c2, c3 = st.columns(3)
        c1.metric("Total SKS", f"{rekap_ips['total_sks_semester']} SKS")
        c2.metric("IP Semester (IPS)", f"{rekap_ips['ips']:.2f}")
        c3.metric("Predikat", rekap_ips["predikat_ips"])

        # Tombol untuk menghapus seluruh daftar mata kuliah di sesi ini
        if st.button("Reset Daftar Mata Kuliah", key="reset_ips"):
            st.session_state.daftar_mk = []
            st.rerun()
    else:
        st.info("Belum ada mata kuliah yang ditambahkan. Silakan isi form di atas.")


# =====================================================================
# TAB 2: HITUNG IPK KUMULATIF
# =====================================================================
with tab2:
    st.subheader("Hitung IPK Kumulatif")
    st.write("Gabungkan riwayat IPK sebelumnya dengan nilai mata kuliah yang diinput pada Tab 1.")

    # Input riwayat IPK dan total SKS semester sebelumnya
    col_lama1, col_lama2 = st.columns(2)
    ipk_lama = col_lama1.number_input("IPK Sebelumnya", min_value=0.0, max_value=4.0, value=3.40, step=0.01)
    sks_lama = col_lama2.number_input("Total SKS Sebelumnya", min_value=0, max_value=160, value=20, step=1)

    if st.button("Hitung IPK Kumulatif"):
        # Buat objek Mahasiswa dengan data riwayat lama, lalu tambahkan MK baru dari Tab 1
        mhs_ipk = Mahasiswa(ipk_lama=ipk_lama, sks_lama=sks_lama)
        for mk in st.session_state.daftar_mk:
            mhs_ipk.tambah_matkul(mk)

        rekap_akhir = buat_rekap(mhs_ipk)
        total_sks_semua = sks_lama + rekap_akhir["total_sks_semester"]

        st.divider()
        k1, k2, k3 = st.columns(3)
        k1.metric("Total SKS Kumulatif", f"{total_sks_semua} SKS")
        k2.metric("IPK Akhir", f"{rekap_akhir['ipk_kumulatif']:.2f}")
        k3.metric("Status Predikat", rekap_akhir["predikat_ipk"])

        if not st.session_state.daftar_mk:
            st.warning("Catatan: Belum ada mata kuliah baru di Tab 1, sehingga IPK masih sama dengan IPK sebelumnya.")


# =====================================================================
# TAB 3: SIMULASI TARGET IPK & REKOMENDASI NILAI
# =====================================================================
with tab3:
    st.subheader("Simulasi Target IPK Semester Depan")

    # Input kondisi IPK saat ini dan target IPK yang ingin dicapai
    col_s1, col_s2 = st.columns(2)
    ipk_skrg = col_s1.number_input("IPK Saat Ini", min_value=0.0, max_value=4.0, value=3.40, step=0.01, key="sim_ipk")
    sks_skrg = col_s2.number_input("Total SKS Sudah Ditempuh", min_value=1, max_value=160, value=20, step=1, key="sim_sks")

    col_s3, col_s4 = st.columns(2)
    sks_depan = col_s3.number_input("Rencana SKS Semester Depan", min_value=1, max_value=24, value=18, step=1)
    target_ipk = col_s4.number_input("Target IPK yang Diinginkan", min_value=0.0, max_value=4.0, value=3.60, step=0.01)

    st.markdown("---")
    st.markdown("**(Opsional) Daftar Rencana Mata Kuliah Semester Depan untuk Rekomendasi Nilai:**")
    # Form opsional untuk menambahkan daftar mata kuliah yang akan diambil semester depan
    with st.form("form_rencana", clear_on_submit=True):
        r_col1, r_col2 = st.columns([3, 1])
        nama_rencana = r_col1.text_input("Nama Mata Kuliah Rencana", placeholder="Contoh: Struktur Data")
        sks_rencana_mk = r_col2.number_input("SKS", min_value=1, max_value=6, value=3, step=1)
        tambah_rencana = st.form_submit_button("Tambah ke Rencana")

        if tambah_rencana:
            if nama_rencana.strip():
                st.session_state.daftar_mk_rencana.append({
                    "nama": nama_rencana.strip(),
                    "sks": int(sks_rencana_mk)
                })
            else:
                st.error("Nama mata kuliah rencana tidak boleh kosong.")

    # Tampilkan tabel daftar mata kuliah rencana jika sudah diisi
    if st.session_state.daftar_mk_rencana:
        rows_rencana = [[item["nama"], item["sks"]] for item in st.session_state.daftar_mk_rencana]
        render_tabel_markdown(["Mata Kuliah Rencana", "SKS"], rows_rencana)
        st.write("")
        if st.button("Hapus Daftar Rencana"):
            st.session_state.daftar_mk_rencana = []
            st.rerun()

    # Jalankan perhitungan minimal IP dan pencarian kombinasi nilai rekursif
    if st.button("Hitung Simulasi & Rekomendasi", type="primary"):
        ip_min, bisa_dicapai, pesan_simulasi = hitung_ip_minimal(ipk_skrg, sks_skrg, sks_depan, target_ipk)

        if ip_min is None:
            st.error(pesan_simulasi)
        else:
            st.metric("Minimal IP Semester Depan", f"{ip_min:.2f}")
            if bisa_dicapai:
                st.success(pesan_simulasi)

                # Jika pengguna mengisi daftar mata kuliah rencana, cari rekomendasi nilainya
                if st.session_state.daftar_mk_rencana:
                    total_sks_list = sum(m["sks"] for m in st.session_state.daftar_mk_rencana)
                    if total_sks_list != sks_depan:
                        st.warning(f"Total SKS pada daftar rencana ({total_sks_list} SKS) berbeda dengan Rencana SKS Semester Depan ({sks_depan} SKS). Rekomendasi dihitung berdasarkan daftar mata kuliah di atas.")

                    # Panggil algoritma rekursif dari logika.py
                    kombinasi = cari_kombinasi_nilai(st.session_state.daftar_mk_rencana, ip_min)
                    if kombinasi:
                        st.markdown("### 💡 Contoh Kombinasi Nilai yang Memenuhi Target:")
                        for idx, opsi in enumerate(kombinasi, start=1):
                            st.write(f"**Opsi {idx}:**")
                            rows_opsi = [[item["nama"], item["sks"], item["nilai"]] for item in opsi]
                            render_tabel_markdown(["Mata Kuliah", "SKS", "Target Nilai"], rows_opsi)
                            st.write("")
                    else:
                        st.info("Tidak ditemukan kombinasi nilai yang memenuhi target untuk daftar mata kuliah tersebut.")
            else:
                st.error(pesan_simulasi)