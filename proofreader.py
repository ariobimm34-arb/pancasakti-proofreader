import streamlit as st
import requests
import urllib.parse

# --- PENGATURAN HALAMAN WEB ---
st.set_page_config(page_title="PancaSakti-Proofreader", page_icon="logo_kampus.png", layout="wide")

# --- MENAMPILKAN LOGO DI KIRI ATAS ---
col_logo, col_kosong = st.columns([1, 8])
with col_logo:
    try:
        # Pastikan file logo_kampus.png ada di folder yang sama
        st.image("logo_kampus.png", width=80) 
    except:
        pass


# --- HEADER APLIKASI (POSISI TENGAH) ---
st.markdown("<h1 style='text-align: center;'>PancaSakti-Proofreader 📝✨</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px;'>Asisten AI Cerdas untuk Mengecek Tata Bahasa & Typo Mahasiswa</p>", unsafe_allow_html=True)
st.write("---")


# --- KONTROL PANEL UTAMA (DROPDOWN RATA TENGAH) ---
st.markdown("<p style='text-align: center; font-weight: bold; font-size: 16px;'>⚙️ Pilih Mode Perbaikan AI:</p>", unsafe_allow_html=True)

# Menggunakan 3 kolom untuk menjepit dropdown agar pas di tengah
col_kiri, col_tengah, col_kanan = st.columns([1, 2, 1])
with col_tengah:
    mode = st.selectbox(
        label="Mode Perbaikan",
        options=["🔍 Rapihkan Typo", "👔 Ubah Bahasa ke Akademik", "🌐 Terjemahkan ke Bahasa Inggris"],
        label_visibility="collapsed"
    )
st.write("---")


# --- FUNGSI PROSES TEKS AI (EXPLAINABLE AI) ---
def proses_teks_ai(teks, mode_pilihan):
    if "Typo" in mode_pilihan:
        instruksi = f"""Tolong perbaiki typo, tanda baca, dan ejaan pada teks berikut. 
        Kamu WAJIB membalas dengan format persis seperti ini:
        
        [ HASIL PERBAIKAN ]
        (Tuliskan teks utuh yang sudah rapi di sini)
        
        [ DAFTAR TYPO YANG DITEMUKAN ]
        - kata yang salah -> perbaikannya
        - kata yang salah -> perbaikannya
        
        Teks asli: {teks}"""
        
    elif "Akademik" in mode_pilihan:
        instruksi = f"""Tolong ubah teks berikut menjadi bahasa Indonesia yang sangat formal, akademis, dan baku. 
        Kamu WAJIB membalas dengan format persis seperti ini:
        
        [ HASIL PERBAIKAN ]
        (Tuliskan teks utuh yang sudah formal di sini)
        
        [ CATATAN PERUBAHAN ]
        - kata/kalimat tidak baku -> perbaikannya
        - kata/kalimat tidak baku -> perbaikannya
        
        Teks asli: {teks}"""
        
    else:
        instruksi = f"Translate the following Indonesian text into highly professional and academic English, suitable for a university journal. Provide only the translation without any intro/outro: {teks}"

    safe_prompt = urllib.parse.quote(instruksi)
    api_url = f"https://text.pollinations.ai/{safe_prompt}"
    
    try:
        response = requests.get(api_url)
        if response.status_code == 200:
            return response.text
        else:
            return f"Error sistem. Status Code: {response.status_code}"
    except Exception as e:
        return "Gagal terhubung ke server AI. Cek koneksi internetmu."


# --- LAYOUT 2 KOLOM (SIMETRIS) ---
col1, col2 = st.columns(2)

with col1:
    st.markdown("<h4 style='text-align: center;'>📥 Teks Asli</h4>", unsafe_allow_html=True)
    
    input_text = st.text_area(
        label="Teks Asli",
        height=350,  
        placeholder="Tempel paragraf skripsi/tugasmu di sini...\n\nContoh: skirpsi ini mambahas tentang AI yg bisa bantu ngetik spy lbih cpat...",
        label_visibility="collapsed" 
    )
    
    st.caption(f"Jumlah kata: {len(input_text.split())} kata")
    proses_btn = st.button("Proses Teks AI 🚀", use_container_width=True)

with col2:
    st.markdown("<h4 style='text-align: center;'>📤 Hasil Perbaikan AI</h4>", unsafe_allow_html=True)
    
    output_placeholder = st.empty()
    caption_placeholder = st.empty()
    btn_placeholder = st.empty()
    
    output_placeholder.text_area(
        label="Hasil AI", 
        value="Hasil perbaikan dan catatan kesalahan akan muncul di sini...", 
        height=350, 
        label_visibility="collapsed", 
        disabled=True
    )
    caption_placeholder.caption("Menunggu proses...")
    btn_placeholder.button("💾 Download Hasil (.txt)", disabled=True, use_container_width=True)


# --- LOGIKA SAAT TOMBOL PROSES DITEKAN ---
if proses_btn:
    if not input_text.strip():
        st.warning("⚠️ Teks aslinya masih kosong, jangan lupa diisi dulu ya!")
    else:
        with st.spinner("AI sedang menganalisis kesalahan dan merapikan teksmu..."):
            hasil = proses_teks_ai(input_text, mode)
            
            output_placeholder.text_area(
                label="Hasil AI Selesai", 
                value=hasil, 
                height=350, 
                label_visibility="collapsed"
            )
            caption_placeholder.caption("✅ Analisis selesai")
            
            btn_placeholder.download_button(
                label="💾 Download Hasil (.txt)",
                data=hasil,
                file_name="Hasil_Perbaikan_PancaProofreader.txt",
                mime="text/plain",
                use_container_width=True
            )
