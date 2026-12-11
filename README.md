# Portal Akademik & Repositori Karya Dosen — `idihermansyah.my.id`

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io)

Portal akademik digital terintegrasi untuk mendokumentasikan Tri Dharma Perguruan Tinggi, jalur pintasan ekosistem riset, repositori publikasi ilmiah, serta sistem kolaborasi penerbitan karya mahasiswa bimbingan **Idi Hermansyah, S.Kom., M.Kom.**

## Arsitektur 3-Peran & Validasi Alur Data Terintegrasi
1. **Antarmuka Publik (Umum):** Pencarian publikasi real-time, filter kategori, salin format sitasi APA, akses materi kuliah/RPS, ekspor data CSV, akses jalur pintasan website, serta formulir **Registrasi Akun Mahasiswa Bimbingan** (dengan input **Judul Skripsi / Riset / Jurnal**).
2. **Ruang Mahasiswa Bimbingan (Tervalidasi Dosen):** Mahasiswa mendaftar dengan NIM, menunggu persetujuan Admin Dosen, lalu dapat login menggunakan NIM & Kata Sandi untuk mengajukan/menerbitkan hasil **Skripsi / Riset / Jurnal** yang terhubung langsung dengan akun mahasiswa tersebut.
3. **Ruang Admin Pengelola Dosen:** Dilindungi autentikasi ID & PIN ter-hash (SHA-256) untuk memvalidasi registrasi mahasiswa, memoderasi & menerbitkan (`ACC`) karya mahasiswa, mengelola jalur pintasan website, menyunting profil, dan mengunduh log keamanan.
4. **Penyimpanan Atomik & Non-Destruktif:** Setiap transaksi disimpan secara atomik (`atomic JSON write`) dan pembaruan kode tidak mengganggu data yang sudah masuk.

## Langkah Deploy ke GitHub & Streamlit Community Cloud
1. Buat repositori baru di GitHub (misalnya `portal-idihermansyah`).
2. Unggah seluruh isi folder `03_Siap_Upload_GitHub_dan_Streamlit` ke repositori tersebut.
3. Buka [share.streamlit.io](https://share.streamlit.io), pilih repositori Anda, tentukan file utama `streamlit_app.py`, lalu klik **Deploy**.
4. Hubungkan domain kustom `idihermansyah.my.id` pada pengaturan domain Streamlit Cloud Anda.
