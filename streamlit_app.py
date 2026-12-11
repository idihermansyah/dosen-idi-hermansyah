import os
import json
import hashlib
from datetime import datetime
import streamlit as st
import pandas as pd

# ------------------------------------------------------------------------------
# KONFIGURASI HALAMAN & GAYA VISUAL EKSEKUTIF (DEEP NAVY & AMBER GOLD)
# ------------------------------------------------------------------------------
st.set_page_config(
    page_title="idihermansyah.my.id | Portal Akademik & Repositori Karya Dosen",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Lora:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

h1, h2, h3, .serif-title {
    font-family: 'Lora', serif !important;
    letter-spacing: -0.01em;
}

.mono-badge {
    font-family: 'JetBrains Mono', monospace;
    background: rgba(251, 191, 36, 0.16);
    color: #FDE68A;
    border: 1px solid rgba(251, 191, 36, 0.4);
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    display: inline-block;
}

.role-banner-public {
    background: linear-gradient(90deg, #F1F5F9 0%, #E2E8F0 100%);
    border-left: 5px solid #0F294A;
    padding: 0.75rem 1.1rem;
    border-radius: 12px;
    margin-bottom: 1rem;
    color: #1E293B;
    font-size: 0.85rem;
}

.role-banner-student {
    background: linear-gradient(90deg, #EEF2FF 0%, #E0E7FF 100%);
    border-left: 5px solid #4338CA;
    padding: 0.75rem 1.1rem;
    border-radius: 12px;
    margin-bottom: 1rem;
    color: #1E1B4B;
    font-size: 0.85rem;
    font-weight: 600;
}

.role-banner-admin {
    background: linear-gradient(90deg, #FEF3C7 0%, #FDE68A 100%);
    border-left: 5px solid #B45309;
    padding: 0.75rem 1.1rem;
    border-radius: 12px;
    margin-bottom: 1rem;
    color: #78350F;
    font-size: 0.85rem;
    font-weight: 600;
}

.hero-card {
    background: linear-gradient(135deg, #09192F 0%, #0F294A 55%, #173B68 100%);
    border-radius: 20px;
    padding: 2.2rem 2.4rem;
    color: #FFFFFF;
    border: 1px solid rgba(251, 191, 36, 0.25);
    box-shadow: 0 18px 38px -12px rgba(9, 25, 47, 0.35);
    margin-bottom: 1.5rem;
}

.hero-subtitle {
    color: #CBD5E1;
    font-size: 0.95rem;
    line-height: 1.65;
    margin-top: 0.65rem;
    max-width: 820px;
}

.metric-box {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-top: 3px solid #0F294A;
    border-radius: 14px;
    padding: 1rem 1.2rem;
    text-align: center;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
}
.metric-val {
    font-family: 'Lora', serif;
    font-size: 1.75rem;
    font-weight: 700;
    color: #0F294A;
}
.metric-lbl {
    font-size: 0.78rem;
    font-weight: 600;
    color: #64748B;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

.elegant-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 1.25rem 1.35rem;
    margin-bottom: 0.85rem;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.03);
}
.badge-web {
    background: #0F294A;
    color: #FFFFFF;
    padding: 3px 10px;
    border-radius: 6px;
    font-size: 0.72rem;
    font-weight: 600;
}
.badge-karya {
    background: #065F46;
    color: #FFFFFF;
    padding: 3px 10px;
    border-radius: 6px;
    font-size: 0.72rem;
    font-weight: 600;
}
.badge-mhs {
    background: #3730A3;
    color: #FFFFFF;
    padding: 3px 10px;
    border-radius: 6px;
    font-size: 0.72rem;
    font-weight: 600;
}
.badge-cat {
    background: #F1F5F9;
    color: #334155;
    padding: 3px 10px;
    border-radius: 6px;
    font-size: 0.72rem;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

DATA_FILE = os.path.join("data", "database_idihermansyah.json")


def save_database(payload):
    """Menyimpan perubahan data secara atomik ke JSON dengan stempel waktu pembaruan."""
    os.makedirs("data", exist_ok=True)
    payload.setdefault("metadata_penelitian", {})["terakhir_diperbarui"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    tmp_file = f"{DATA_FILE}.tmp"
    with open(tmp_file, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4, ensure_ascii=False)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_file, DATA_FILE)


def load_database():
    """Memuat basis data JSON secara aman dan memvalidasi seluruh kunci skema."""
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(DATA_FILE):
        fallback = {
            "metadata_penelitian": {
                "peneliti_utama": "Idi Hermansyah, S.Kom., M.Kom.",
                "jabatan_fungsional": "Lektor / Dosen Tetap",
                "domain_target": "idihermansyah.my.id",
                "afiliasi": "Fakultas Ilmu Komputer • Universitas Nusantara",
                "email": "idi.hermansyah@univ.ac.id",
                "bio_singkat": "Portal akademik dan repositori publikasi ilmiah dosen.",
                "metrik_akademik": {"total_publikasi": 0, "sitasi_scholar": 0, "h_index": 0, "hki_paten": 0},
                "username_dosen": "idihermansyah",
                "pin_dosen_hash": hashlib.sha256("123456".encode()).hexdigest(),
                "versi_sistem": "5.2.0-ValidatedMultiRole"
            },
            "akun_mahasiswa": [],
            "log_aktivitas_autentikasi": [],
            "jalur_pintasan": [],
            "repositori_karya": [],
            "pengajaran_materi": []
        }
        save_database(fallback)
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    data.setdefault("akun_mahasiswa", [])
    data.setdefault("log_aktivitas_autentikasi", [])
    data.setdefault("jalur_pintasan", [])
    data.setdefault("repositori_karya", [])
    data.setdefault("pengajaran_materi", [])
    return data


def catat_log_aktivitas(payload, aktor, peran, aksi, status, keterangan):
    """Mencatat setiap aktivitas login, registrasi, validasi, dan publikasi ke log audit JSON."""
    logs = payload.setdefault("log_aktivitas_autentikasi", [])
    logs.insert(0, {
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "aktor": aktor,
        "peran": peran,
        "aksi": aksi,
        "status": status,
        "keterangan": keterangan
    })
    payload["log_aktivitas_autentikasi"] = logs[:300]
    save_database(payload)


db = load_database()
meta = db.get("metadata_penelitian", {})
metrik = meta.get("metrik_akademik", {})

# Inisialisasi Session State 3 Peran: 'UMUM', 'MAHASISWA', 'ADMIN_DOSEN'
if "user_role" not in st.session_state:
    st.session_state.user_role = "UMUM"
if "active_user_id" not in st.session_state:
    st.session_state.active_user_id = ""
if "active_user_name" not in st.session_state:
    st.session_state.active_user_name = ""
if "active_user_prodi" not in st.session_state:
    st.session_state.active_user_prodi = ""

pending_mhs = [m for m in db.get("akun_mahasiswa", []) if m.get("status_validasi") == "MENUNGGU_VALIDASI"]
pending_karya_mhs = [k for k in db.get("repositori_karya", []) if k.get("status_moderasi") == "MENUNGGU_ACC_DOSEN"]

# ------------------------------------------------------------------------------
# SIDEBAR: PUSAT LOGIN 3-PERAN (UMUM, MAHASISWA BIMBINGAN, ADMIN DOSEN)
# ------------------------------------------------------------------------------
with st.sidebar:
    st.markdown(f"### 🌐 `{meta.get('domain_target', 'idihermansyah.my.id')}`")
    st.caption(f"{meta.get('jabatan_fungsional', 'Dosen Profesional')} • {meta.get('afiliasi', '')}")
    st.divider()

    if st.session_state.user_role == "UMUM":
        st.info("👁️ **ANTARMUKA PUBLIK (UMUM)**

Akses terbuka untuk masyarakat umum, mitra riset, dan mahasiswa.")

        with st.expander("🎓 Login Mahasiswa Bimbingan", expanded=False):
            with st.form("form_login_mhs_sidebar"):
                nim_in = st.text_input("NIM Mahasiswa", placeholder="Contoh: 210401089")
                pwd_mhs_in = st.text_input("Kata Sandi Mahasiswa", type="password", placeholder="••••••")
                if st.form_submit_button("Masuk Ruang Mahasiswa", use_container_width=True):
                    akun_cocok = next(
                        (m for m in db.get("akun_mahasiswa", []) if m.get("nim") == nim_in.strip()),
                        None
                    )
                    if not akun_cocok:
                        catat_log_aktivitas(db, nim_in.strip() or "ANONIM", "MAHASISWA", "LOGIN_MAHASISWA", "GAGAL", "NIM tidak ditemukan.")
                        st.error("NIM belum terdaftar. Silakan registrasi pada Tab Registrasi & Login.")
                    elif akun_cocok.get("password_hash") != hashlib.sha256(pwd_mhs_in.encode()).hexdigest():
                        catat_log_aktivitas(db, nim_in.strip(), "MAHASISWA", "LOGIN_MAHASISWA", "GAGAL", "Kata sandi salah.")
                        st.error("Kata sandi mahasiswa tidak sesuai!")
                    elif akun_cocok.get("status_validasi") == "MENUNGGU_VALIDASI":
                        catat_log_aktivitas(db, nim_in.strip(), "MAHASISWA", "LOGIN_MAHASISWA", "TERTUNDA", "Akun menunggu validasi Dosen.")
                        st.warning("⏳ Akun Anda **masih menunggu validasi** dari Dosen Pembimbing (Idi Hermansyah).")
                    elif akun_cocok.get("status_validasi") == "DITOLAK":
                        catat_log_aktivitas(db, nim_in.strip(), "MAHASISWA", "LOGIN_MAHASISWA", "DITOLAK", "Akun ditolak oleh Dosen.")
                        st.error("❌ Pendaftaran akun Anda ditolak oleh Dosen Pembimbing.")
                    else:
                        st.session_state.user_role = "MAHASISWA"
                        st.session_state.active_user_id = akun_cocok.get("nim")
                        st.session_state.active_user_name = akun_cocok.get("nama")
                        st.session_state.active_user_prodi = akun_cocok.get("prodi", "")
                        catat_log_aktivitas(db, akun_cocok.get("nim"), "MAHASISWA", "LOGIN_MAHASISWA", "BERHASIL", f"Mahasiswa {akun_cocok.get('nama')} masuk ke ruang publikasi.")
                        st.rerun()

        with st.expander("🛡️ Login Admin Pengelola Dosen", expanded=False):
            with st.form("form_login_dosen_sidebar"):
                uname_in = st.text_input("ID / Username Dosen", value="idihermansyah")
                pin_in = st.text_input("PIN Keamanan Dosen", type="password", placeholder="••••••", help="PIN default: 123456")
                if st.form_submit_button("Masuk Ruang Admin Dosen", use_container_width=True, type="primary"):
                    valid_user = meta.get("username_dosen", "idihermansyah").lower()
                    valid_hash = meta.get("pin_dosen_hash")
                    if uname_in.strip().lower() == valid_user and hashlib.sha256(pin_in.encode()).hexdigest() == valid_hash:
                        st.session_state.user_role = "ADMIN_DOSEN"
                        st.session_state.active_user_id = uname_in.strip()
                        st.session_state.active_user_name = meta.get("peneliti_utama", "Idi Hermansyah")
                        catat_log_aktivitas(db, uname_in.strip(), "ADMIN_DOSEN", "LOGIN_ADMIN", "BERHASIL", "Admin Dosen berhasil login.")
                        st.rerun()
                    else:
                        catat_log_aktivitas(db, uname_in.strip() or "ANONIM", "ADMIN_DOSEN", "LOGIN_ADMIN", "GAGAL", "Kredensial Admin Dosen salah.")
                        st.error("Username atau PIN Admin Dosen salah!")

    elif st.session_state.user_role == "MAHASISWA":
        st.info(f"🎓 **RUANG MAHASISWA AKTIF**

**{st.session_state.active_user_name}**
NIM: `{st.session_state.active_user_id}`
Status: **Tervalidasi Dosen ✅**")
        if st.button("🚪 Logout ke Antarmuka Umum", use_container_width=True):
            catat_log_aktivitas(db, st.session_state.active_user_id, "MAHASISWA", "LOGOUT_MAHASISWA", "BERHASIL", "Mahasiswa keluar dari sesi.")
            st.session_state.user_role = "UMUM"
            st.session_state.active_user_id = ""
            st.session_state.active_user_name = ""
            st.rerun()

    elif st.session_state.user_role == "ADMIN_DOSEN":
        st.success(f"🛡️ **ADMIN DOSEN AKTIF**

**{st.session_state.active_user_name}**
ID: `{st.session_state.active_user_id}`")
        if len(pending_mhs) > 0 or len(pending_karya_mhs) > 0:
            st.warning(f"🔔 **Notifikasi Validasi:**
- {len(pending_mhs)} Akun Mahasiswa baru
- {len(pending_karya_mhs)} Karya Mahasiswa menunggu ACC")
        if st.button("🚪 Logout ke Antarmuka Umum", use_container_width=True):
            catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "LOGOUT_ADMIN", "BERHASIL", "Admin Dosen keluar dari sesi.")
            st.session_state.user_role = "UMUM"
            st.session_state.active_user_id = ""
            st.session_state.active_user_name = ""
            st.rerun()

    st.divider()
    st.markdown("#### 📌 Jalur Pintasan Tersemat")
    pinned_shortcuts = [s for s in db.get("jalur_pintasan", []) if s.get("pinned")]
    if pinned_shortcuts:
        for sc in pinned_shortcuts:
            st.markdown(f"🔗 **[{sc.get('title')}]({sc.get('url')})**  \n<span style='font-size:11px;color:#64748B;'>{sc.get('category')}</span>", unsafe_allow_html=True)
    else:
        st.caption("Belum ada pintasan yang disematkan.")

    st.divider()
    st.caption(f"Versi Sistem: `{meta.get('versi_sistem', '5.2.0')}`")
    st.caption(f"Pembaruan Data: {meta.get('terakhir_diperbarui', '-')}")

# ------------------------------------------------------------------------------
# BANNER INDIKATOR PERAN PENGGUNA AKTIF
# ------------------------------------------------------------------------------
if st.session_state.user_role == "UMUM":
    st.markdown("""
    <div class="role-banner-public">
        🌐 <strong>Mode Antarmuka Publik (Umum):</strong> Anda dapat menjelajahi karya ilmiah dosen, jalur pintasan riset, publikasi jurnal mahasiswa, atau melakukan <strong>Registrasi Akun Mahasiswa Bimbingan</strong> pada tab paling kanan.
    </div>
    """, unsafe_allow_html=True)
elif st.session_state.user_role == "MAHASISWA":
    st.markdown(f"""
    <div class="role-banner-student">
        🎓 <strong>Mode Ruang Mahasiswa Bimbingan ({st.session_state.active_user_name} — NIM: {st.session_state.active_user_id}):</strong> Akun Anda telah divalidasi oleh Dosen Pembimbing. Silakan buka tab <strong>✍️ Ruang Penerbitan Karya Mahasiswa</strong> untuk mengajukan hasil Skripsi/Riset/Jurnal Anda.
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
    <div class="role-banner-admin">
        🛡️ <strong>Mode Ruang Admin Pengelola Dosen ({st.session_state.active_user_name}):</strong> Anda memiliki kendali penuh untuk memvalidasi registrasi mahasiswa, menyetujui penerbitan karya mahasiswa, mengelola jalur pintasan, dan memantau integritas basis data.
    </div>
    """, unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# HERO SECTION EKSEKUTIF
# ------------------------------------------------------------------------------
st.markdown(f"""
<div class="hero-card">
    <span class="mono-badge">PORTAL AKADEMIK RESMI • {meta.get('domain_target', 'idihermansyah.my.id')}</span>
    <h1 style="color:#FFFFFF; margin-top:0.85rem; margin-bottom:0.2rem; font-size:2.15rem;">
        {meta.get('peneliti_utama', 'Idi Hermansyah, S.Kom., M.Kom.')}
    </h1>
    <div style="color:#FDE68A; font-weight:600; font-size:0.95rem;">
        {meta.get('jabatan_fungsional', 'Lektor')} — {meta.get('afiliasi', '')}
    </div>
    <p class="hero-subtitle">{meta.get('bio_singkat', '')}</p>
</div>
""", unsafe_allow_html=True)

karya_publik = [k for k in db.get("repositori_karya", []) if k.get("status_moderasi", "TERBIT") == "TERBIT"]
jml_mhs_terbit = len([k for k in karya_publik if k.get("category") == "Jurnal Mahasiswa"])
jml_pintasan = len(db.get("jalur_pintasan", []))

m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown(f'<div class="metric-box"><div class="metric-val">{max(len(karya_publik), metrik.get("total_publikasi", 0))}</div><div class="metric-lbl">Total Publikasi Terbit</div></div>', unsafe_allow_html=True)
with m2:
    st.markdown(f'<div class="metric-box"><div class="metric-val">{metrik.get("sitasi_scholar", 342)}</div><div class="metric-lbl">Sitasi Akademik</div></div>', unsafe_allow_html=True)
with m3:
    st.markdown(f'<div class="metric-box"><div class="metric-val">{jml_mhs_terbit}</div><div class="metric-lbl">Karya Mahasiswa Terbit</div></div>', unsafe_allow_html=True)
with m4:
    st.markdown(f'<div class="metric-box"><div class="metric-val">{jml_pintasan}</div><div class="metric-lbl">Jalur Pintasan Aktif</div></div>', unsafe_allow_html=True)

st.write("")

# ------------------------------------------------------------------------------
# STRUKTUR TAB DINAMIS BERDASARKAN 3 PERAN (UMUM, MAHASISWA, ADMIN DOSEN)
# ------------------------------------------------------------------------------
if st.session_state.user_role == "UMUM":
    tab_pintasan, tab_karya, tab_mhs, tab_ajar, tab_auth_portal = st.tabs([
        "🔗 Jalur Pintasan Website & Karya",
        "📚 Repositori Karya & Publikasi",
        "🎓 Publikasi Jurnal Mahasiswa",
        "📖 Pengajaran & Materi Kuliah",
        "🔐 Registrasi Mahasiswa & Login"
    ])
    tab_ruang_mhs = None
    tab_dosen = None
elif st.session_state.user_role == "MAHASISWA":
    tab_pintasan, tab_karya, tab_mhs, tab_ajar, tab_ruang_mhs = st.tabs([
        "🔗 Jalur Pintasan Website & Karya",
        "📚 Repositori Karya & Publikasi",
        "🎓 Publikasi Jurnal Mahasiswa",
        "📖 Pengajaran & Materi Kuliah",
        "✍️ Ruang Penerbitan Karya Mahasiswa"
    ])
    tab_auth_portal = None
    tab_dosen = None
else:
    tab_pintasan, tab_karya, tab_mhs, tab_ajar, tab_dosen = st.tabs([
        "🔗 Jalur Pintasan Website & Karya",
        "📚 Repositori Karya & Publikasi",
        "🎓 Publikasi Jurnal Mahasiswa",
        "📖 Pengajaran & Materi Kuliah",
        f"🛡️ Ruang Admin Dosen ({len(pending_mhs) + len(pending_karya_mhs)} Pending)"
    ])
    tab_auth_portal = None
    tab_ruang_mhs = None

# === TAB 1: JALUR PINTASAN KHUSUS WEBSITE & KARYA LAIN DOSEN ===
with tab_pintasan:
    st.subheader("Hub Jalur Pintasan Khusus Website & Karya Dosen")
    st.caption("Akses terpusat menuju aplikasi hasil penelitian, portal jurnal, repositori kode sumber terbuka, dan buku digital.")

    f_col1, f_col2 = st.columns([2, 1])
    with f_col1:
        jenis_filter = st.radio(
            "Saring Jenis Pintasan:",
            ["Semua Pintasan", "Website & Aplikasi Dosen", "Tautan Karya & Riset Khusus", "Tersemat"],
            horizontal=True
        )
    with f_col2:
        cari_sc = st.text_input("Cari nama pintasan...", placeholder="Misal: Jurnal, Lab AI, GitHub...")

    sc_list = db.get("jalur_pintasan", [])
    if jenis_filter == "Website & Aplikasi Dosen":
        sc_list = [s for s in sc_list if s.get("group") == "Website"]
    elif jenis_filter == "Tautan Karya & Riset Khusus":
        sc_list = [s for s in sc_list if s.get("group") == "Karya"]
    elif jenis_filter == "Tersemat":
        sc_list = [s for s in sc_list if s.get("pinned")]

    if cari_sc:
        sc_list = [
            s for s in sc_list
            if cari_sc.lower() in s.get("title", "").lower() or cari_sc.lower() in s.get("desc", "").lower()
        ]

    if not sc_list:
        st.info("Tidak ditemukan jalur pintasan yang sesuai dengan kriteria filter.")
    else:
        cols = st.columns(2)
        for idx, item in enumerate(sc_list):
            with cols[idx % 2]:
                is_web = item.get("group") == "Website"
                badge_html = '<span class="badge-web">Website Dosen</span>' if is_web else '<span class="badge-karya">Karya Khusus</span>'
                pin_mark = " 📌" if item.get("pinned") else ""
                st.markdown(f"""
                <div class="elegant-card">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.55rem;">
                        <div>{badge_html} <span class="badge-cat">{item.get('category', '')}</span></div>
                        <span style="font-size:0.75rem; color:#64748B;">{pin_mark}</span>
                    </div>
                    <h4 style="margin:0 0 0.35rem 0; color:#0F172A;">{item.get('title', '')}</h4>
                    <p style="font-size:0.85rem; color:#475569; line-height:1.55; margin-bottom:0.7rem;">{item.get('desc', '')}</p>
                    <code style="font-size:0.75rem; color:#0F294A;">{item.get('url', '')}</code>
                </div>
                """, unsafe_allow_html=True)
                st.link_button(f"Kunjungi {item.get('title')} ↗", item.get("url", "#"), use_container_width=True)

# === TAB 2: REPOSITORI KARYA & PUBLIKASI ===
with tab_karya:
    st.subheader("Repositori Karya Ilmiah & Kekayaan Intelektual")
    c_search, c_cat, c_exp = st.columns([2.2, 1.2, 1])
    with c_search:
        q_karya = st.text_input("Pencarian Karya:", placeholder="Cari judul artikel, penulis, penerbit, tahun, atau DOI...")
    with c_cat:
        kat_karya = st.selectbox("Kategori Publikasi:", ["Semua", "Jurnal Ilmiah", "Buku & Modul", "Jurnal Mahasiswa", "HKI", "Prosiding"])
    with c_exp:
        st.write("")
        st.write("")
        df_export = pd.DataFrame(karya_publik)
        if not df_export.empty:
            st.download_button(
                "📥 Unduh Katalog (CSV)",
                data=df_export.to_csv(index=False).encode("utf-8"),
                file_name="katalog_karya_idihermansyah.csv",
                mime="text/csv",
                use_container_width=True
            )

    filtered_karya = [
        w for w in karya_publik
        if (kat_karya == "Semua" or w.get("category") == kat_karya)
        and (
            q_karya.lower() in w.get("title", "").lower()
            or q_karya.lower() in w.get("authors", "").lower()
            or q_karya.lower() in w.get("publisher", "").lower()
            or q_karya.lower() in str(w.get("year", ""))
        )
    ]

    if not filtered_karya:
        st.warning("Belum ada publikasi karya terbit yang cocok dengan kata kunci pencarian Anda.")
    else:
        for w in filtered_karya:
            cat_badge = "badge-mhs" if w.get("category") == "Jurnal Mahasiswa" else "badge-web"
            st.markdown(f"""
            <div class="elegant-card">
                <div style="margin-bottom:0.45rem;">
                    <span class="{cat_badge}">{w.get('category')}</span>
                    <span class="badge-cat">{w.get('year')}</span>
                    <span style="font-family:'JetBrains Mono',monospace; font-size:0.74rem; color:#64748B; margin-left:6px;">
                        {w.get('doi', '')}
                    </span>
                </div>
                <h4 style="margin:0.2rem 0 0.3rem 0; color:#0F172A; font-size:1.08rem;">{w.get('title')}</h4>
                <div style="font-size:0.83rem; font-weight:600; color:#334155;">{w.get('authors')}</div>
                <div style="font-size:0.82rem; font-weight:600; color:#0F294A; margin-bottom:0.5rem;">{w.get('publisher')}</div>
                <p style="font-size:0.85rem; color:#475569; line-height:1.6; margin-bottom:0;">{w.get('abstract', '')}</p>
            </div>
            """, unsafe_allow_html=True)
            col_a, col_b = st.columns([3, 1])
            with col_a:
                with st.expander("📋 Salin Sitasi Format APA (7th Edition)"):
                    apa_text = f"{w.get('authors')} ({w.get('year')}). {w.get('title')}. {w.get('publisher')}. {w.get('doi', '')}".strip()
                    st.code(apa_text, language="text")
            with col_b:
                if w.get("url_pdf"):
                    st.link_button("📄 Tautan Dokumen", w.get("url_pdf"), use_container_width=True)

# === TAB 3: PUBLIKASI JURNAL MAHASISWA ===
with tab_mhs:
    st.subheader("Etalase Publikasi & Hasil Karya Mahasiswa Bimbingan")
    st.caption("Dokumentasi luaran artikel ilmiah dan prototipe hasil kolaborasi penelitian skripsi/tugas akhir yang telah divalidasi dosen pembimbing.")

    mhs_works = [w for w in karya_publik if w.get("category") == "Jurnal Mahasiswa"]
    if not mhs_works:
        st.info("Belum ada data publikasi jurnal mahasiswa yang terbit.")
    else:
        for m in mhs_works:
            st.markdown(f"""
            <div class="elegant-card" style="border-left: 4px solid #3730A3;">
                <div style="margin-bottom:0.4rem;">
                    <span class="badge-mhs">Kolaborasi Bimbingan • Tervalidasi Dosen</span>
                    <span class="badge-cat">Tahun {m.get('year')}</span>
                </div>
                <h4 style="margin:0.2rem 0 0.4rem 0; color:#0F172A;">{m.get('title')}</h4>
                <div style="background:#F8FAFC; border:1px solid #E2E8F0; border-radius:10px; padding:0.65rem 0.9rem; margin-bottom:0.55rem; font-size:0.83rem;">
                    <div><strong>Mahasiswa Penulis Utama:</strong> {m.get('studentAuthor') or m.get('authors')}</div>
                    <div><strong>Dosen Pembimbing:</strong> {meta.get('peneliti_utama')}</div>
                    <div><strong>Jurnal / Forum Terbit:</strong> <span style="color:#0F294A; font-weight:600;">{m.get('publisher')}</span></div>
                </div>
                <p style="font-size:0.84rem; color:#475569; margin-bottom:0;">{m.get('abstract', '')}</p>
            </div>
            """, unsafe_allow_html=True)

# === TAB 4: PENGAJARAN & MATERI KULIAH ===
with tab_ajar:
    st.subheader("Pengajaran, RPS & Bahan Ajar Perkuliahan")
    st.caption("Akses terbuka Rencana Pembelajaran Semester (RPS) dan silabus mata kuliah yang diampu.")
    mk_list = db.get("pengajaran_materi", [])
    if mk_list:
        cols_mk = st.columns(3)
        for idx, mk in enumerate(mk_list):
            with cols_mk[idx % 3]:
                st.markdown(f"""
                <div class="elegant-card">
                    <span class="badge-web">{mk.get('kode_mk')}</span>
                    <span class="badge-cat">{mk.get('sks')} SKS</span>
                    <h4 style="margin:0.6rem 0 0.25rem 0; color:#0F172A;">{mk.get('nama_mk')}</h4>
                    <div style="font-size:0.78rem; color:#64748B; font-weight:600; margin-bottom:0.5rem;">{mk.get('semester')}</div>
                    <p style="font-size:0.83rem; color:#475569; line-height:1.5;">{mk.get('deskripsi')}</p>
                </div>
                """, unsafe_allow_html=True)

# === TAB KHUSUS REGISTRASI MAHASISWA & LOGIN (TAMPIL SAAT MODE UMUM) ===
if tab_auth_portal is not None:
    with tab_auth_portal:
        col_reg, col_log = st.columns([1.15, 1])

        with col_reg:
            st.markdown("""
            <div class="elegant-card" style="border-top: 4px solid #3730A3;">
                <h3 style="margin-bottom:0.2rem; color:#1E1B4B;">📝 Registrasi Akun Mahasiswa Bimbingan</h3>
                <p style="font-size:0.83rem; color:#64748B;">Daftarkan akun mahasiswa Anda untuk menerbitkan hasil karya/jurnal bimbingan. Akun akan aktif setelah <strong>divalidasi oleh Dosen Pembimbing</strong>.</p>
            </div>
            """, unsafe_allow_html=True)
            with st.form("form_registrasi_mahasiswa", clear_on_submit=True):
                reg_nim = st.text_input("Nomor Induk Mahasiswa (NIM) *", placeholder="Contoh: 220401105")
                reg_nama = st.text_input("Nama Lengkap Mahasiswa *", placeholder="Contoh: Ahmad Fauzi")
                reg_prodi = st.selectbox("Program Studi *", ["Teknik Informatika", "Sistem Informasi", "Ilmu Komputer", "Teknologi Informasi"])
                reg_email = st.text_input("Email Akademik / Aktif *", placeholder="nama.nim@mhs.univ.ac.id")
                reg_jenis_rencana = st.selectbox("Fokus Luaran Bimbingan *", ["Skripsi", "Riset / Penelitian", "Jurnal Ilmiah Mahasiswa"])
                reg_riset = st.text_input("Judul Skripsi / Riset / Jurnal *", placeholder="Tuliskan judul skripsi, riset, atau artikel jurnal bimbingan Anda")
                reg_pwd = st.text_input("Buat Kata Sandi Akun *", type="password", placeholder="Minimal 4 karakter")
                reg_pwd2 = st.text_input("Ulangi Kata Sandi *", type="password", placeholder="Ketik ulang kata sandi")

                if st.form_submit_button("Ajukan Registrasi ke Dosen Pembimbing", type="primary", use_container_width=True):
                    if not (reg_nim.strip() and reg_nama.strip() and reg_riset.strip() and reg_pwd.strip()):
                        st.error("Seluruh kolom bertanda (*) wajib diisi dengan lengkap.")
                    elif len(reg_pwd.strip()) < 4:
                        st.error("Kata sandi minimal terdiri dari 4 karakter.")
                    elif reg_pwd != reg_pwd2:
                        st.error("Konfirmasi kata sandi tidak cocok!")
                    elif any(m.get("nim") == reg_nim.strip() for m in db.get("akun_mahasiswa", [])):
                        st.warning("NIM tersebut sudah terdaftar dalam sistem. Silakan login atau hubungi Dosen Pembimbing.")
                    else:
                        db["akun_mahasiswa"].insert(0, {
                            "nim": reg_nim.strip(),
                            "nama": reg_nama.strip(),
                            "prodi": reg_prodi,
                            "email": reg_email.strip(),
                            "jenis_luaran": reg_jenis_rencana,
                            "judul_riset": reg_riset.strip(),
                            "password_hash": hashlib.sha256(reg_pwd.strip().encode()).hexdigest(),
                            "status_validasi": "MENUNGGU_VALIDASI",
                            "tanggal_daftar": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "divalidasi_oleh": "",
                            "tanggal_validasi": ""
                        })
                        catat_log_aktivitas(db, reg_nim.strip(), "MAHASISWA", "REGISTRASI_AKUN_MHS", "MENUNGGU_VALIDASI", f"Registrasi [{reg_jenis_rencana}] oleh {reg_nama.strip()} ({reg_prodi}).")
                        st.success(f"✅ Registrasi atas nama **{reg_nama.strip()} ({reg_nim.strip()})** berhasil tersimpan! Silakan tunggu validasi dari **{meta.get('peneliti_utama')}** sebelum login.")

        with col_log:
            st.markdown("""
            <div class="elegant-card" style="border-top: 4px solid #0F294A;">
                <h3 style="margin-bottom:0.2rem; color:#0F294A;">🔑 Login Ruang Mahasiswa / Admin Dosen</h3>
                <p style="font-size:0.83rem; color:#64748B;">Pilih peran akses Anda untuk masuk ke dashboard pengelolaan.</p>
            </div>
            """, unsafe_allow_html=True)

            role_choice = st.radio("Pilih Peran Login:", ["🎓 Mahasiswa Bimbingan", "🛡️ Admin Pengelola Dosen"], horizontal=True)
            if role_choice == "🎓 Mahasiswa Bimbingan":
                with st.form("form_login_mhs_main"):
                    m_nim = st.text_input("NIM Mahasiswa", placeholder="Contoh: 210401089")
                    m_pwd = st.text_input("Kata Sandi", type="password", placeholder="Demo akun aktif: NIM 210401089 / sandi mhs123")
                    if st.form_submit_button("🔓 Masuk ke Ruang Mahasiswa", use_container_width=True, type="primary"):
                        akun = next((m for m in db.get("akun_mahasiswa", []) if m.get("nim") == m_nim.strip()), None)
                        if not akun:
                            st.error("NIM tidak ditemukan. Silakan lakukan registrasi pada formulir di samping.")
                        elif akun.get("password_hash") != hashlib.sha256(m_pwd.encode()).hexdigest():
                            st.error("Kata sandi salah.")
                        elif akun.get("status_validasi") != "DISETUJUI":
                            st.warning(f"Status akun Anda saat ini: **{akun.get('status_validasi')}**. Menunggu persetujuan Admin Dosen.")
                        else:
                            st.session_state.user_role = "MAHASISWA"
                            st.session_state.active_user_id = akun.get("nim")
                            st.session_state.active_user_name = akun.get("nama")
                            st.session_state.active_user_prodi = akun.get("prodi", "")
                            catat_log_aktivitas(db, akun.get("nim"), "MAHASISWA", "LOGIN_MAHASISWA", "BERHASIL", "Login melalui Tab Portal Autentikasi.")
                            st.rerun()
            else:
                with st.form("form_login_dosen_main"):
                    u_main = st.text_input("ID / Username Dosen", value="idihermansyah")
                    p_main = st.text_input("PIN Keamanan Dosen", type="password", placeholder="PIN default: 123456")
                    if st.form_submit_button("🔓 Masuk ke Ruang Admin Dosen", use_container_width=True, type="primary"):
                        valid_user = meta.get("username_dosen", "idihermansyah").lower()
                        valid_hash = meta.get("pin_dosen_hash")
                        if u_main.strip().lower() == valid_user and hashlib.sha256(p_main.encode()).hexdigest() == valid_hash:
                            st.session_state.user_role = "ADMIN_DOSEN"
                            st.session_state.active_user_id = u_main.strip()
                            st.session_state.active_user_name = meta.get("peneliti_utama", "Idi Hermansyah")
                            catat_log_aktivitas(db, u_main.strip(), "ADMIN_DOSEN", "LOGIN_ADMIN", "BERHASIL", "Login Admin Dosen melalui Tab Portal Autentikasi.")
                            st.rerun()
                        else:
                            catat_log_aktivitas(db, u_main.strip() or "ANONIM", "ADMIN_DOSEN", "LOGIN_ADMIN", "GAGAL", "Gagal login Admin Dosen.")
                            st.error("Username atau PIN Admin Dosen tidak valid.")

# === TAB KHUSUS RUANG MAHASISWA BIMBINGAN (TAMPIL SETELAH LOGIN MAHASISWA TERVALIDASI) ===
if tab_ruang_mhs is not None and st.session_state.user_role == "MAHASISWA":
    with tab_ruang_mhs:
        st.subheader(f"✍️ Ruang Penerbitan Hasil Karya Mahasiswa — {st.session_state.active_user_name}")
        st.info("Karya yang Anda ajukan akan masuk ke antrean validasi **Dosen Pembimbing (Idi Hermansyah)** sebelum ditampilkan secara resmi di etalase publik.")

        col_m1, col_m2 = st.columns([1.2, 1])
        with col_m1:
            with st.form("form_submit_karya_mhs", clear_on_submit=True):
                st.markdown("#### Ajukan Penerbitan Hasil Skripsi / Riset / Jurnal")
                km_judul = st.text_input("Judul Skripsi / Riset / Jurnal *", placeholder="Masukkan judul lengkap karya ilmiah Anda")
                km_jenis = st.selectbox("Kategori Luaran", ["Jurnal Mahasiswa", "Laporan Skripsi / Tugas Akhir", "Hasil Riset / Prototipe", "Prosiding Seminar"])
                km_tahun = st.number_input("Tahun Terbit / Penyelesaian", min_value=2020, max_value=2035, value=datetime.now().year)
                km_jurnal = st.text_input("Nama Jurnal / Repositori Skripsi / Forum Riset *", placeholder="Contoh: Jurnal Teknologi Informasi (SINTA 2) atau Repositori Skripsi Kampus")
                km_doi = st.text_input("DOI / ISSN / Nomor Registrasi (Jika ada)")
                km_url = st.text_input("Tautan Artikel / Naskah Skripsi / Demo Riset (https://...)")
                km_abs = st.text_area("Abstrak / Ringkasan Skripsi, Riset, atau Jurnal *")

                if st.form_submit_button("Kirim Karya untuk Divalidasi Dosen", type="primary", use_container_width=True):
                    if km_judul.strip() and km_jurnal.strip() and km_abs.strip():
                        mhs_identitas = f"{st.session_state.active_user_name} (NIM. {st.session_state.active_user_id})"
                        db["repositori_karya"].insert(0, {
                            "id": int(datetime.now().timestamp()),
                            "title": km_judul.strip(),
                            "category": "Jurnal Mahasiswa",
                            "sub_category": km_jenis,
                            "year": int(km_tahun),
                            "publisher": km_jurnal.strip(),
                            "authors": f"{st.session_state.active_user_name} (Mhs), {meta.get('peneliti_utama')}",
                            "studentAuthor": mhs_identitas,
                            "studentNim": st.session_state.active_user_id,
                            "doi": km_doi.strip(),
                            "url_pdf": km_url.strip(),
                            "abstract": km_abs.strip(),
                            "status_moderasi": "MENUNGGU_ACC_DOSEN",
                            "tanggal_pengajuan": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        })
                        catat_log_aktivitas(db, st.session_state.active_user_id, "MAHASISWA", "AJUKAN_KARYA_MHS", "MENUNGGU_ACC_DOSEN", f"Mengajukan [{km_jenis}]: {km_judul.strip()[:45]}")
                        st.success("✅ Karya berhasil tersimpan! Menunggu persetujuan/validasi dari Dosen Pembimbing.")
                        st.rerun()
                    else:
                        st.error("Judul Skripsi/Riset/Jurnal, nama jurnal/forum, dan abstrak wajib diisi.")

        with col_m2:
            st.markdown("#### Status Pengajuan Karya Saya")
            my_works = [k for k in db.get("repositori_karya", []) if k.get("studentNim") == st.session_state.active_user_id or st.session_state.active_user_id in k.get("studentAuthor", "")]
            if not my_works:
                st.caption("Anda belum mengajukan publikasi karya melalui portal ini.")
            else:
                for mw in my_works:
                    st_mod = mw.get("status_moderasi", "TERBIT")
                    ikon_st = "✅ TERBIT DI ETALASE PUBLIK" if st_mod == "TERBIT" else ("⏳ MENUNGGU VALIDASI DOSEN" if st_mod == "MENUNGGU_ACC_DOSEN" else "❌ PERLU REVISI")
                    st.markdown(f"""
                    <div class="elegant-card">
                        <div style="font-size:0.75rem; font-weight:700; color:#3730A3; margin-bottom:0.3rem;">{ikon_st}</div>
                        <div style="font-weight:700; color:#0F172A; font-size:0.92rem;">{mw.get('title')}</div>
                        <div style="font-size:0.78rem; color:#64748B; margin-top:0.2rem;">{mw.get('publisher')} ({mw.get('year')})</div>
                    </div>
                    """, unsafe_allow_html=True)

# === TAB 5: RUANG ADMIN PENGELOLA DOSEN (TAMPIL SETELAH LOGIN ADMIN DOSEN) ===
if tab_dosen is not None and st.session_state.user_role == "ADMIN_DOSEN":
    with tab_dosen:
        st.success(f"✅ **Ruang Admin Dosen Terautentikasi (`{st.session_state.active_user_id}`)** — Kelola validasi akun mahasiswa, moderasi karya mahasiswa, jalur pintasan, dan profil.")

        sub_val_mhs, sub_sc, sub_pub, sub_prof, sub_audit = st.tabs([
            f"🎓 Validasi Mahasiswa & Karya ({len(pending_mhs) + len(pending_karya_mhs)})",
            "➕ Kelola Jalur Pintasan",
            "➕ Tambah / Hapus Publikasi",
            "👤 Edit Profil & Kredensial",
            "📜 Log Aktivitas & Integritas Data"
        ])

        with sub_val_mhs:
            st.markdown("#### 1. Validasi Registrasi Akun Mahasiswa Bimbingan")
            daftar_mhs = db.get("akun_mahasiswa", [])
            if not daftar_mhs:
                st.info("Belum ada mahasiswa yang mendaftar.")
            else:
                for idx_m, mhs in enumerate(daftar_mhs):
                    st_val = mhs.get("status_validasi", "MENUNGGU_VALIDASI")
                    warna_border = "#F59E0B" if st_val == "MENUNGGU_VALIDASI" else ("#10B981" if st_val == "DISETUJUI" else "#EF4444")
                    st.markdown(f"""
                    <div class="elegant-card" style="border-left: 5px solid {warna_border};">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <strong>{mhs.get('nama')} (NIM: {mhs.get('nim')}) — {mhs.get('prodi')}</strong>
                            <span class="badge-cat">Status: {st_val}</span>
                        </div>
                        <div style="font-size:0.82rem; color:#334155; margin-top:0.3rem;"><strong>Judul Skripsi/Riset/Jurnal ({mhs.get('jenis_luaran', 'Riset')}):</strong> {mhs.get('judul_riset')}</div>
                        <div style="font-size:0.75rem; color:#64748B; margin-top:0.2rem;">Email: {mhs.get('email')} • Daftar: {mhs.get('tanggal_daftar')}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    b_col1, b_col2, b_col3, _ = st.columns([1.2, 1.2, 1.2, 3])
                    with b_col1:
                        if st_val != "DISETUJUI" and st.button("✅ Setujui Akun", key=f"acc_mhs_{mhs.get('nim')}_{idx_m}", type="primary"):
                            mhs["status_validasi"] = "DISETUJUI"
                            mhs["divalidasi_oleh"] = meta.get("peneliti_utama")
                            mhs["tanggal_validasi"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "VALIDASI_AKUN_MHS", "DISETUJUI", f"Menyetujui akun mahasiswa {mhs.get('nama')} ({mhs.get('nim')}).")
                            st.rerun()
                    with b_col2:
                        if st_val != "DITOLAK" and st.button("❌ Tolak Akun", key=f"rej_mhs_{mhs.get('nim')}_{idx_m}"):
                            mhs["status_validasi"] = "DITOLAK"
                            catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "VALIDASI_AKUN_MHS", "DITOLAK", f"Menolak akun mahasiswa {mhs.get('nama')} ({mhs.get('nim')}).")
                            st.rerun()
                    with b_col3:
                        if st.button("🗑️ Hapus Data", key=f"del_mhs_{mhs.get('nim')}_{idx_m}"):
                            db["akun_mahasiswa"] = [x for x in db["akun_mahasiswa"] if x.get("nim") != mhs.get("nim")]
                            catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "HAPUS_AKUN_MHS", "BERHASIL", f"Menghapus data akun mahasiswa {mhs.get('nim')}.")
                            st.rerun()

            st.divider()
            st.markdown("#### 2. Validasi / ACC Penerbitan Karya Mahasiswa")
            antrean_karya = [k for k in db.get("repositori_karya", []) if k.get("status_moderasi") == "MENUNGGU_ACC_DOSEN"]
            if not antrean_karya:
                st.success("Tidak ada pengajuan karya mahasiswa yang menunggu persetujuan saat ini.")
            else:
                for idx_ak, ak in enumerate(antrean_karya):
                    st.markdown(f"""
                    <div class="elegant-card" style="border-left: 5px solid #4338CA;">
                        <span class="badge-mhs">Menunggu Validasi Penerbitan</span>
                        <h4 style="margin:0.4rem 0 0.2rem 0;">{ak.get('title')}</h4>
                        <div style="font-size:0.82rem; font-weight:600;">Penulis: {ak.get('authors')}</div>
                        <div style="font-size:0.8rem; color:#0F294A;">Jurnal/Forum: {ak.get('publisher')} ({ak.get('year')})</div>
                        <p style="font-size:0.82rem; color:#475569; margin-top:0.4rem;">{ak.get('abstract')}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    ka1, ka2, _ = st.columns([1.4, 1.4, 3])
                    with ka1:
                        if st.button("✅ Validasi & Terbitkan ke Publik", key=f"acc_karya_{ak.get('id')}_{idx_ak}", type="primary"):
                            ak["status_moderasi"] = "TERBIT"
                            ak["tanggal_terbit_acc"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "ACC_KARYA_MAHASISWA", "TERBIT", f"Menyetujui & menerbitkan karya mahasiswa: {ak.get('title')[:45]}")
                            st.rerun()
                    with ka2:
                        if st.button("❌ Kembalikan / Revisi", key=f"rev_karya_{ak.get('id')}_{idx_ak}"):
                            ak["status_moderasi"] = "PERLU_REVISI"
                            catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "REVISI_KARYA_MAHASISWA", "PERLU_REVISI", f"Mengembalikan karya mahasiswa untuk revisi: {ak.get('title')[:45]}")
                            st.rerun()

        with sub_sc:
            col_form_sc, col_list_sc = st.columns([1.1, 1])
            with col_form_sc:
                with st.form("form_sc_baru", clear_on_submit=True):
                    st.markdown("#### Tambah Jalur Pintasan Website / Karya")
                    sc_grp = st.selectbox("Kelompok Pintasan", ["Website", "Karya"])
                    sc_ttl = st.text_input("Nama Website / Karya *", placeholder="Contoh: Portal Jurnal SINTA Kampus")
                    sc_cat = st.text_input("Kategori Label", value="Aplikasi Riset")
                    sc_url = st.text_input("URL Lengkap *", placeholder="https://...")
                    sc_dsc = st.text_area("Deskripsi Singkat", placeholder="Jelaskan kegunaan website atau karya ini...")
                    sc_pin = st.checkbox("Sematkan di Sidebar Teratas", value=True)
                    if st.form_submit_button("Simpan Jalur Pintasan", type="primary", use_container_width=True):
                        if sc_ttl and sc_url:
                            clean_url = sc_url if sc_url.startswith(("http://", "https://")) else f"https://{sc_url}"
                            db["jalur_pintasan"].insert(0, {
                                "id": int(datetime.now().timestamp()),
                                "group": sc_grp,
                                "title": sc_ttl.strip(),
                                "category": sc_cat.strip(),
                                "url": clean_url.strip(),
                                "desc": sc_dsc.strip(),
                                "pinned": sc_pin
                            })
                            catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "TAMBAH_PINTASAN", "BERHASIL", f"Menambahkan pintasan: {sc_ttl.strip()}")
                            st.success("Jalur pintasan baru berhasil ditambahkan!")
                            st.rerun()
                        else:
                            st.error("Nama pintasan dan URL wajib diisi.")

            with col_list_sc:
                st.markdown("#### Daftar Pintasan Terdaftar")
                for idx_s, s_item in enumerate(db.get("jalur_pintasan", [])):
                    c_s1, c_s2 = st.columns([3.5, 1])
                    with c_s1:
                        st.write(f"**{s_item.get('title')}** (`{s_item.get('group')}`)")
                    with c_s2:
                        if st.button("Hapus", key=f"del_sc_{s_item.get('id')}_{idx_s}"):
                            db["jalur_pintasan"] = [x for x in db["jalur_pintasan"] if x.get("id") != s_item.get("id")]
                            catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "HAPUS_PINTASAN", "BERHASIL", f"Menghapus pintasan: {s_item.get('title')}")
                            st.rerun()

        with sub_pub:
            col_form_w, col_list_w = st.columns([1.2, 1])
            with col_form_w:
                with st.form("form_karya_baru", clear_on_submit=True):
                    st.markdown("#### Publikasikan Karya Dosen / Jurnal Mahasiswa")
                    w_ttl = st.text_input("Judul Karya / Artikel Ilmiah *")
                    w_cat = st.selectbox("Kategori", ["Jurnal Ilmiah", "Jurnal Mahasiswa", "Buku & Modul", "HKI", "Prosiding"])
                    w_yr = st.number_input("Tahun Terbit", min_value=2000, max_value=2035, value=datetime.now().year)
                    w_pub = st.text_input("Nama Jurnal / Penerbit / No. Sertifikat HKI *")
                    w_mhs = st.text_input("Nama Mahasiswa & NIM (Isi jika kategori Jurnal Mahasiswa)")
                    w_doi = st.text_input("DOI / ISBN / Nomor Pencatatan")
                    w_pdf = st.text_input("Tautan Dokumen / PDF (Opsional)")
                    w_abs = st.text_area("Abstrak / Ringkasan Karya")
                    if st.form_submit_button("Publikasikan Langsung", type="primary", use_container_width=True):
                        if w_ttl and w_pub:
                            penulis_str = (
                                f"{w_mhs.strip()} (Mhs), {meta.get('peneliti_utama')}"
                                if (w_cat == "Jurnal Mahasiswa" and w_mhs.strip())
                                else meta.get("peneliti_utama")
                            )
                            db["repositori_karya"].insert(0, {
                                "id": int(datetime.now().timestamp()),
                                "title": w_ttl.strip(),
                                "category": w_cat,
                                "year": int(w_yr),
                                "publisher": w_pub.strip(),
                                "authors": penulis_str,
                                "studentAuthor": w_mhs.strip(),
                                "studentNim": "",
                                "doi": w_doi.strip(),
                                "url_pdf": w_pdf.strip(),
                                "abstract": w_abs.strip(),
                                "status_moderasi": "TERBIT"
                            })
                            catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "TAMBAH_KARYA", "BERHASIL", f"Mempublikasikan [{w_cat}]: {w_ttl.strip()[:45]}")
                            st.success("Karya baru berhasil dipublikasikan!")
                            st.rerun()
                        else:
                            st.error("Judul karya dan nama jurnal/penerbit wajib diisi.")

            with col_list_w:
                st.markdown("#### Kelola Karya Tersimpan")
                for idx_w, w_item in enumerate(db.get("repositori_karya", [])):
                    cw1, cw2 = st.columns([3.5, 1])
                    with cw1:
                        st.write(f"**{w_item.get('title')[:48]}...** (`{w_item.get('status_moderasi', 'TERBIT')}`)")
                    with cw2:
                        if st.button("Hapus", key=f"del_w_{w_item.get('id')}_{idx_w}"):
                            db["repositori_karya"] = [x for x in db["repositori_karya"] if x.get("id") != w_item.get("id")]
                            catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "HAPUS_KARYA", "BERHASIL", f"Menghapus karya: {w_item.get('title')[:45]}")
                            st.rerun()

        with sub_prof:
            with st.form("form_profil_dosen"):
                st.markdown("#### Pembaruan Identitas, Domain & Kredensial Login")
                p_nama = st.text_input("Nama Lengkap & Gelar Akademik", value=meta.get("peneliti_utama", ""))
                p_jab = st.text_input("Jabatan Fungsional", value=meta.get("jabatan_fungsional", ""))
                p_dom = st.text_input("Nama Domain Utama", value=meta.get("domain_target", "idihermansyah.my.id"))
                p_aff = st.text_input("Afiliasi / Fakultas & Perguruan Tinggi", value=meta.get("afiliasi", ""))
                p_eml = st.text_input("Email Akademik", value=meta.get("email", ""))
                p_bio = st.text_area("Ringkasan Kepakaran & Profil", value=meta.get("bio_singkat", ""))
                st.divider()
                p_user = st.text_input("ID / Username Login Dosen", value=meta.get("username_dosen", "idihermansyah"))
                new_pin = st.text_input("PIN Keamanan Baru (Kosongkan jika tidak ingin mengubah)", type="password")
                if st.form_submit_button("Simpan Perubahan Profil & Kredensial", type="primary"):
                    meta["peneliti_utama"] = p_nama.strip()
                    meta["jabatan_fungsional"] = p_jab.strip()
                    meta["domain_target"] = p_dom.strip()
                    meta["afiliasi"] = p_aff.strip()
                    meta["email"] = p_eml.strip()
                    meta["bio_singkat"] = p_bio.strip()
                    if p_user.strip():
                        meta["username_dosen"] = p_user.strip()
                        st.session_state.active_user_id = p_user.strip()
                    if len(new_pin.strip()) >= 4:
                        meta["pin_dosen_hash"] = hashlib.sha256(new_pin.strip().encode()).hexdigest()
                    catat_log_aktivitas(db, st.session_state.active_user_id, "ADMIN_DOSEN", "UPDATE_PROFIL", "BERHASIL", "Memperbarui profil akademik dan kredensial.")
                    st.success("Profil dan kredensial dosen berhasil diperbarui!")
                    st.rerun()

        with sub_audit:
            st.markdown("#### 📜 Riwayat Log Aktivitas & Verifikasi Integritas Basis Data")
            st.caption("Mencatat seluruh percobaan login, registrasi mahasiswa, validasi dosen, dan perubahan publikasi.")
            logs_data = db.get("log_aktivitas_autentikasi", [])
            if logs_data:
                df_logs = pd.DataFrame(logs_data)
                st.dataframe(df_logs, use_container_width=True, hide_index=True)
                st.download_button(
                    "📥 Unduh Log Keamanan (CSV)",
                    data=df_logs.to_csv(index=False).encode("utf-8"),
                    file_name="audit_log_idihermansyah.csv",
                    mime="text/csv"
                )
            else:
                st.info("Belum ada catatan log aktivitas.")
