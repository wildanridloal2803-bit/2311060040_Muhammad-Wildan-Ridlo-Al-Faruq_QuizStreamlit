import streamlit as st
import pandas as pd

# 1. Judul halaman dan kalimat petunjuk
st.title("Form Pendaftaran Seminar Teknologi")
st.write(
    "Silakan lengkapi formulir di bawah ini dengan data yang valid untuk mendaftar Seminar Teknologi Kampus."
)

# Inisialisasi penyimpanan data peserta di session_state
if "peserta" not in st.session_state:
    st.session_state.peserta = []

# 2. Form pendaftaran dengan 9 field sesuai studi kasus
with st.form("form_pendaftaran_seminar"):
    nama = st.text_input("Nama lengkap")
    nim = st.text_input("NIM", placeholder="Masukkan 10 digit angka")
    email = st.text_input("Email", placeholder="contoh@kampus.ac.id")
    prodi = st.selectbox(
        "Program studi",
        ["Sistem Informasi", "Teknik Informatika", "Manajemen Informatika"],
    )
    semester = st.number_input(
        "Semester",
        min_value=1,
        max_value=14,
        step=1,
        value=1,
    )
    jenis_kelamin = st.radio("Jenis kelamin", ["Laki-laki", "Perempuan"])
    sesi = st.multiselect(
        "Sesi yang diikuti",
        [
            "Sesi 1: AI untuk Pemula",
            "Sesi 2: Web Development",
            "Sesi 3: Data Science",
        ],
    )
    alasan = st.text_area("Alasan mengikuti (opsional)")
    pernyataan = st.checkbox("Saya menyatakan bahwa data yang diisi sudah benar")

    submitted = st.form_submit_button("Daftar")

# 3. Validasi seluruh aturan saat tombol Daftar ditekan
if submitted:
    errors = []

    if not nama.strip():
        errors.append("Nama lengkap wajib diisi.")
    if not (nim.strip().isdigit() and len(nim.strip()) == 10):
        errors.append("NIM wajib terdiri dari 10 digit angka.")
    if "@" not in email or "." not in email:
        errors.append("Email harus mengandung karakter '@' dan '.'.")
    if not (1 <= semester <= 14):
        errors.append("Semester harus berada di antara 1 sampai 14.")
    if len(sesi) < 1:
        errors.append("Minimal pilih 1 sesi yang diikuti.")
    if not pernyataan:
        errors.append("Pernyataan data benar wajib dicentang.")

    if errors:
        for err in errors:
            st.error(err)
    else:
        # 4a & 4b. Tampilkan pesan sukses dan simpan ke session_state
        st.session_state.peserta.append(
            {
                "Nama Lengkap": nama.strip(),
                "NIM": nim.strip(),
                "Email": email.strip(),
                "Program Studi": prodi,
                "Semester": int(semester),
                "Jenis Kelamin": jenis_kelamin,
                "Sesi yang Diikuti": ", ".join(sesi),
                "Alasan Mengikuti": alasan.strip() if alasan.strip() else "-",
            }
        )
        st.success(f"Terima kasih, {nama.strip()}! Pendaftaran berhasil.")

# 4c & 4d. Tampilkan daftar peserta, jumlah pendaftar, dan tombol unduh CSV
st.divider()
st.subheader("Daftar Peserta")
st.metric(label="Jumlah Pendaftar", value=len(st.session_state.peserta))

if st.session_state.peserta:
    df_peserta = pd.DataFrame(st.session_state.peserta)
    st.dataframe(df_peserta)

    # 5. Tombol unduh CSV
    csv_data = df_peserta.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Unduh Daftar Peserta (CSV)",
        data=csv_data,
        file_name="daftar_peserta_seminar.csv",
        mime="text/csv",
    )
else:
    st.info("Belum ada peserta yang mendaftar.")