import streamlit as st
import sys
import os
import google.generativeai as genai
import time

# --- 1. KONFIGURASI API KEY ---
# Masukkan API Key Google Gemini BARU kamu di sini
GOOGLE_API_KEY = "AIzaSyBzeIS3cQtvUsBItdKZk1NAvtfTDi7w0Pg" 

# Konfigurasi Gemini
genai.configure(api_key=GOOGLE_API_KEY)

# Kita gunakan model yang stabil dan hemat kuota
try:
    model = genai.GenerativeModel('models/gemini-flash-latest')
except:
    # Fallback jika model 1.5 tidak terdeteksi
    model = genai.GenerativeModel('gemini-pro')

# --- SETUP PATH PROYEK ---
# Agar folder 'src' terbaca dari dalam folder 'app'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.search_engine import LawSearchEngine

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Konsultan Hukum AI", page_icon="⚖️")
st.title("Teman Hukum AI")
st.caption("TUGAS AKHIR MATAKULIAH KECERDASAN BUATAN - Alfian Rifqy Kurniawan (A11.2023.15279)")

# --- 2. LOAD SEARCH ENGINE (TF-IDF) ---
@st.cache_resource
def load_engine():
    engine = LawSearchEngine("data/data_hukum.csv") 
    engine.build_model()
    return engine

try:
    engine = load_engine()
except Exception as e:
    st.error(f"Error Database: {e}")
    st.stop()

# --- 3. FUNGSI OTAK CERDAS (STREAMING) ---
def generate_smart_response(user_query, retrieval_results):
    """
    Fungsi ini menyusun prompt dan mengirimnya ke Gemini dengan mode STREAM.
    """
    
    # Skenario 1: Data ditemukan di CSV
    if retrieval_results:
        top_result = retrieval_results[0] 
        other_results = ""
        for res in retrieval_results[1:]:
            other_results += f"- {res['pasal']}: {res['isi']}\n"

        prompt = f"""
        Kamu adalah asisten hukum profesional (Legal Consultant).
        
        KELUHAN PENGGUNA: "{user_query}"
        
        DATA HUKUM RELEVAN (Fakta Utama):
        - Pasal: {top_result['pasal']}
        - Bunyi: {top_result['isi']}
        - Ancaman: {top_result['hukuman']}
        - Solusi Teknis: {top_result['solusi']}
        
        DATA PENDUKUNG:
        {other_results}
        
        TUGAS:
        Jawablah keluhan pengguna dengan ramah, empatik, dan terstruktur.
        Gunakan format Markdown yang rapi:
        - Gunakan **Bold** untuk poin penting.
        - Gunakan Bullet points untuk langkah-langkah.
        - Pisahkan antar paragraf dengan jelas.
        - Jangan kaku, gunakan bahasa manusia yang mudah dimengerti.
        """
    
    # Skenario 2: Data TIDAK ditemukan
    else:
        prompt = f"""
        Kamu adalah teman curhat hukum yang bijak.
        Pengguna berkata: "{user_query}"
        
        Database internal tidak menemukan pasal spesifik.
        Tugasmu:
        1. Jawab dengan ramah (basa-basi jika perlu).
        2. Jika ini masalah hukum, berikan saran umum yang logis.
        3. Gunakan format paragraf yang rapi dan mudah dibaca.
        """

    # Mengaktifkan stream=True agar teks muncul sepotong-sepotong tapi format tetap utuh
    return model.generate_content(prompt, stream=True)

# --- 4. UI CHATBOT ---
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant", 
        "content": "Halo! Saya siap mendengarkan masalahmu. Silakan cerita kronologinya."
    })

# Tampilkan History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input User
if prompt := st.chat_input("Ceritakan masalahmu di sini..."):
    
    # Tampilkan pesan user
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Proses Jawaban
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        with st.spinner("Sedang menganalisis kasusmu..."):
            # 1. Cari di CSV
            search_results = engine.search(prompt)
            
            # 2. Panggil Gemini dengan mode Stream
            try:
                response_stream = generate_smart_response(prompt, search_results)
                
                # 3. Loop setiap potongan teks dari Google (Native Streaming)
                for chunk in response_stream:
                    if chunk.text:
                        full_response += chunk.text
                        # Update layar setiap ada kata baru masuk
                        message_placeholder.markdown(full_response + "▌")
                
                # Hapus kursor di akhir
                message_placeholder.markdown(full_response)
                
            except Exception as e:
                st.error(f"Terjadi kesalahan koneksi AI: {e}")
                full_response = "Maaf, server AI sedang sibuk. Coba lagi nanti."

    # Simpan jawaban ke memori
    st.session_state.messages.append({"role": "assistant", "content": full_response})