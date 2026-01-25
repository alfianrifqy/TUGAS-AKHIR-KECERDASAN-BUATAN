import streamlit as st
import sys
import os
import google.generativeai as genai
import time
import pandas as pd

# --- 1. KONFIGURASI API KEY ---
GOOGLE_API_KEY = "AIzaSyDzhDhvScnjCNoHJ9_-bWevmHlEkP19Z4k"
genai.configure(api_key=GOOGLE_API_KEY)

try:
    model = genai.GenerativeModel('models/gemini-flash-latest')
except:
    model = genai.GenerativeModel('gemini-pro')

# --- SETUP PATH PROYEK ---
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.search_engine import LawSearchEngine

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Konsultan Hukum AI", page_icon="⚖️")
st.title("Teman Hukum AI")
st.caption(
    "TUGAS AKHIR MATAKULIAH SYSTEM INFORMATION RETRIVAL  \n"
    "Alfian Rifqy Kurniawan (A11.2023.15279)"
)

# --- LOAD SEARCH ENGINE ---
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

# --- STATE GLOBAL ---
if "messages" not in st.session_state:
    st.session_state.messages = [{
        "role": "assistant",
        "content": "Halo! Saya siap mendengarkan masalah hukummu. Silakan ceritakan kronologinya."
    }]

if "response_time" not in st.session_state:
    st.session_state.response_time = None

if "eval_results" not in st.session_state:
    st.session_state.eval_results = None

# --- FUNGSI AI ---
def generate_smart_response(user_query, retrieval_results):

    if retrieval_results:
        top = retrieval_results[0]
        others = ""
        for r in retrieval_results[1:]:
            others += f"- {r['pasal']}: {r['isi']}\n"

        prompt = f"""
Kamu adalah asisten hukum profesional.

KELUHAN PENGGUNA:
"{user_query}"

FAKTA HUKUM UTAMA:
- Pasal: {top['pasal']}
- Bunyi: {top['isi']}
- Ancaman: {top['hukuman']}
- Solusi: {top['solusi']}

DATA PENDUKUNG:
{others}

TUGAS:
Jawab dengan bahasa manusia, empatik, dan terstruktur.
Gunakan Markdown yang rapi.
"""
    else:
        prompt = f"""
Kamu adalah teman curhat hukum yang bijak.

Pengguna berkata:
"{user_query}"

Database tidak menemukan pasal spesifik.
Berikan saran hukum umum dengan bahasa yang ramah.
"""

    return model.generate_content(prompt, stream=True)

# --- TAMPILKAN CHAT HISTORY ---
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- INPUT USER ---
if prompt := st.chat_input("Ceritakan masalahmu di sini..."):

    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        with st.spinner("🔍 Sedang menganalisis kasusmu..."):
            start_time = time.perf_counter()

            search_results = engine.search(prompt)

            try:
                response_stream = generate_smart_response(prompt, search_results)

                for chunk in response_stream:
                    if chunk.text:
                        full_response += chunk.text
                        placeholder.markdown(full_response + "▌")

                placeholder.markdown(full_response)

            except Exception as e:
                full_response = "Maaf, sistem AI sedang bermasalah."
                st.error(e)

            end_time = time.perf_counter()

            st.session_state.response_time = end_time - start_time
            st.session_state.eval_results = search_results

    st.session_state.messages.append(
        {"role": "assistant", "content": full_response}
    )

# --- EVALUASI SISTEM ---
with st.expander("📊 Hasil Evaluasi Sistem"):
    if st.session_state.eval_results and st.session_state.response_time:

        df = pd.DataFrame(st.session_state.eval_results)

        max_sim = df["score"].max()
        avg_sim = df["score"].mean()

        st.write(
            "**Waktu Respons Sistem:**",
            f"{st.session_state.response_time:.4f} detik"
        )
        st.write("**Similarity Tertinggi:**", f"{max_sim:.4f}")
        st.write("**Rata-rata Similarity:**", f"{avg_sim:.4f}")

        st.markdown("**Detail Hasil Pencarian TF-IDF (Cosine Similarity):**")
        st.dataframe(
            df[["pasal", "score"]],
            use_container_width=True
        )

    else:
        st.info("Belum ada evaluasi. Silakan ajukan pertanyaan terlebih dahulu.")
