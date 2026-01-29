import streamlit as st
from functions import hitung_harga, simpan_data

# Konfigurasi Tema & Layout
st.set_page_config(page_title="Sistemik Digital | Web App Solution", page_icon="⚙️", layout="wide")

# --- SIDEBAR (NAVIGASI) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/606/606587.png", width=100) # Icon Tech
    st.title("Sistemik Digital")
    menu = st.radio("Menu Utama", ["Beranda", "Simulasi Harga", "Daftar Prospek"])
    st.info("Eksperimen Python Web App v1.0")

# --- HALAMAN BERANDA ---
if menu == "Beranda":
    col1, col2 = st.columns(2)
    with col1:
        st.title("Ubah Ide Bisnis Jadi 🚀 Aplikasi Web")
        st.write("""
        Kami tidak hanya membuat website. Kami membangun **Sistem Operasional Digital** yang membantu bisnis Anda berjalan otomatis 24/7 menggunakan kekuatan Python.
        """)
        if st.button("Mulai Konsultasi Gratis"):
            st.write("Silakan pilih menu **Simulasi Harga** di samping!")
    with col2:
        # Menampilkan ilustrasi coding
        st.image("https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=600")

# --- HALAMAN KALKULATOR ---
elif menu == "Simulasi Harga":
    st.header("🧮 Simulasi Proyek & Fitur")
    st.write("Sesuaikan budget dengan fitur yang Anda butuhkan.")
    
    with st.container(border=True):
        col_a, col_b = st.columns(2)
        with col_a:
            nama = st.text_input("Nama Lengkap")
            wa = st.text_input("WhatsApp (Aktif)")
        with col_b:
            tipe = st.selectbox("Jenis Sistem", ["Sistem Kasir Web", "Booking System", "Dashboard Data AI"])
            fitur = st.multiselect("Fitur Tambahan", ["Login User", "Notifikasi WA", "Export PDF"])

        estimasi = hitung_harga(tipe, fitur)
        st.subheader(f"Estimasi Investasi: Rp {estimasi:,}")

        if st.button("Konfirmasi & Simpan Penawaran"):
            if nama and wa:
                simpan_data(nama, wa, tipe, fitur, estimasi)
                st.success("✅ Data tersimpan! Tim kami akan menghubungi Anda segera.")
                st.balloons()
            else:
                st.warning("⚠️ Mohon lengkapi Nama dan nomor WhatsApp.")

# --- HALAMAN ADMIN (CEK DATA) ---
elif menu == "Daftar Prospek":
    st.header("📑 Data Calon Pelanggan")
    try:
        import pandas as pd
        df = pd.read_csv('database/leads.csv')
        st.dataframe(df, use_container_width=True)
    except:
        st.info("Belum ada data yang tersimpan di database.")