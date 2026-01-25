# Teman Hukum AI - Chatbot Konsultan Hukum

**Tugas Akhir Matakuliah Sistem Temu Kembali Informasi**  
**Nama:** Alfian Rifqy Kurniawan  
**NIM:** A11.2023.15279

---

## Daftar Isi
1. [Pengenalan Aplikasi](#pengenalan-aplikasi)
2. [Prasyarat Sistem](#prasyarat-sistem)
3. [Instalasi Awal](#instalasi-awal)
4. [Konfigurasi](#konfigurasi)
5. [Menjalankan Aplikasi](#menjalankan-aplikasi)
6. [Cara Menggunakan](#cara-menggunakan)
7. [Struktur Proyek](#struktur-proyek)
8. [Troubleshooting](#troubleshooting)

---

## engenalan Aplikasi

**Teman Hukum AI** adalah chatbot cerdas yang membantu memberikan konsultasi hukum berdasarkan:

- **Algoritma TF-IDF**: Mencari pasal hukum yang paling relevan dari database
- **Google Gemini API**: Menghasilkan jawaban yang ramah dan informatif
- **Streamlit**: Interface web yang user-friendly

### Fitur Utama:
1. Chat interaktif dengan AI legal consultant  
2. Pencarian pasal hukum otomatis dengan TF-IDF  
3. Respons streaming (real-time text generation)  
4. History chat tersimpan dalam session  
5. Format jawaban yang rapi dengan Markdown  

---

## Prasyarat Sistem

Pastikan Anda memiliki:

- **Python 3.10+** (rekomendasi: Python 3.13)
- **Windows/Mac/Linux**
- **Koneksi internet** (untuk API Gemini)
- **Google API Key** (dari Google AI Studio)

---

## Instalasi Awal

### Langkah 1: Clone/Extract Project

### Langkah 2: Buat Virtual Environment
```bash
# Windows
python -m venv .venv

# Aktifkan virtual environment
.venv\Scripts\activate
```

Jika menggunakan PowerShell dan ada error, jalankan:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.venv\Scripts\Activate.ps1
```

### Langkah 3: Install Dependencies
```bash
pip install --upgrade pip
pip install streamlit pandas scikit-learn google-generativeai
```

**Penjelasan packages:**
- `streamlit` - Framework untuk membuat web app
- `pandas` - Data processing
- `scikit-learn` - Machine learning (TF-IDF)
- `google-generativeai` - API Gemini

---

## Konfigurasi

### 1. Setup Google API Key

#### Dapatkan API Key:
1. Buka [Google AI Studio](https://aistudio.google.com)
2. Klik **"Get API Key"**
3. Pilih **"Create API key in new project"**
4. Copy API key yang muncul

#### Masukkan ke Aplikasi:
1. Buka file `app/main.py`
2. Cari baris:
```python
GOOGLE_API_KEY = "AIzaSyBzeIS3cQtvUsBItdKZk1NAvtfTDi7w0Pg" (contoh)
```
3. Ganti dengan API key Anda (jaga kerahasiaan!)

### 2. Verifikasi Data
Pastikan file `data/data_hukum.csv` ada dengan kolom:
- `masalah` - Deskripsi kasus
- `pasal` - Nomor pasal hukum
- `isi` - Isi/bunyi pasal
- `hukuman` - Ancaman hukuman
- `solusi` - Solusi/rekomendasi

---

## Menjalankan Aplikasi

### Terminal Power Shell / CMD

#### Langkah 1: Buka Terminal di Folder Project
```bash
cd sesuaikan dimana project ini berada, contoh D:\Tugas\AI\PROJECT_UAS
```

#### Langkah 2: Aktifkan Virtual Environment
```bash
.venv\Scripts\activate
```

#### Langkah 3: Jalankan Streamlit
```bash
streamlit run app/main.py
```

**Jika berhasil**, browser akan membuka otomatis ke:
```
http://localhost:8501
```

#### Langkah 4: Gunakan Aplikasi
Ketik pertanyaan hukum Anda di input field dan tekan Enter!

---

## Cara Menggunakan

### Screenshot Flow:

```
┌─────────────────────────────────────────┐
│      Teman Hukum AI                     │
├─────────────────────────────────────────┤
│                                         │
│ Nama: Alfian Rifqy Kurniawan            │
│ NIM: A11.2023.15279                     │
│                                         │
├─────────────────────────────────────────┤
│ [Chat History]                          │
│                                         │
│ Bot: Halo! Saya siap mendengarkan...    │
│                                         │
│ You: Saya ingin konsultasi tentang...   │
│                                         │
│ Bot: Anda mengalami kasus yang termasuk │
│      dalam Pasal... dan ancaman hukuman │
│      adalah... Rekomendasi saya...      │
│                                         │
├─────────────────────────────────────────┤
│ Input: "Ceritakan masalahmu di sini..." │
└─────────────────────────────────────────┘
```

### Contoh Pertanyaan:
- "Saya dilanggar hak cipta karya saya, apa yang bisa saya lakukan?"
- "Bagaimana hukum pencurian di Indonesia?"
- "Saya ingin tahu tentang kekerasan dalam rumah tangga"
- "Apa yang harus saya lakukan jika terjadi kecelakaan mobil?"

### Fitur Interaktif:
1. **Chat History** - Semua percakapan tersimpan dalam session
2. **Real-time Streaming** - Melihat jawaban AI muncul kata per kata
3. **Markdown Formatting** - Jawaban terformat dengan bold, bullets, dll
4. **Konteks Otomatis** - AI mengingat riwayat chat Anda

---

## Struktur Proyek

```
PROJECT_UAS/
├── .venv/                    # Virtual environment (auto-created)
├── app/
│   ├── main.py               # Aplikasi Streamlit utama
│   └── cek_model.py          # Testing script
├── data/
│   └── data_hukum.csv        # Database pasal hukum
├── src/
│   ├── __pycache__/          # Cache Python (auto-generated)
│   ├── preprocessing.py      # Text cleaning & preprocessing
│   └── search_engine.py      # TF-IDF search engine
├── README.md                 # File ini
└── requirements.txt          # (Opsional) Daftar dependencies
```

### File Penting:

| File                   | Fungsi                            |
|------------------------|-----------------------------------|
| `app/main.py`          | UI & Logika utama Streamlit       |
| `src/search_engine.py` | TF-IDF search implementation      |
| `src/preprocessing.py` | Text cleaning untuk preprocessing |
| `data/data_hukum.csv`  | Database pasal hukum              |

---

## 🛠️ Troubleshooting

### Error 1: "streamlit: command not found"
**Solusi:**
```bash
# Pastikan venv aktif dan install streamlit
.venv\Scripts\activate
pip install streamlit
```

### Error 2: "ModuleNotFoundError: No module named 'google'"
**Solusi:**
```bash
pip install google-generativeai
```

### Error 3: "API key not valid"
**Solusi:**
1. Verifikasi API key dari [Google AI Studio](https://aistudio.google.com)
2. Pastikan API key di-copy dengan benar (tanpa space)
3. Gunakan API key yang baru jika sudah lama

### Error 4: "FileNotFoundError: data/data_hukum.csv"
**Solusi:**
1. Pastikan file CSV ada di folder `data/`
2. Verifikasi format CSV (ada kolom: masalah, pasal, isi, hukuman, solusi)
3. Buka file CSV dengan Excel/Google Sheets untuk mengecek data

### Error 5: Port 8501 sudah terpakai
**Solusi:**
```bash
# Jalankan di port berbeda
streamlit run app/main.py --server.port 8502
```

### Error 6: "ConnectionError" saat request API
**Solusi:**
1. Cek koneksi internet
2. Pastikan Google API tidak rate-limited
3. Coba lagi setelah beberapa saat

---

## Alur Kerja Aplikasi

```
User Input Query
       ↓
[TF-IDF Search Engine]
  - Tokenize & clean text
  - Hitung cosine similarity
  - Retrieve top 3 pasal terdekat
       ↓
[Generate Prompt]
  - Format hasil search
  - Siapkan instruksi untuk AI
       ↓
[Google Gemini API]
  - Stream response real-time
  - Generate natural language answer
       ↓
[Display to UI]
  - Tampilkan di chat interface
  - Format dengan Markdown
  - Simpan ke history
```

---

## Tips & Trik

1. **Pertanyaan yang Jelas**: Semakin spesifik pertanyaan, semakin relevan jawaban
2. **Jangan Share API Key**: Jangan commit API key ke GitHub
3. **Cache Model**: Model di-cache otomatis (tidak reload setiap kali)
4. **Clear History**: Refresh browser untuk reset chat history
5. **Monitoring**: Buka browser dev tools (F12) untuk debug

---

## Lisensi & Catatan

- Proyek ini adalah tugas akhir untuk mata kuliah Kecerdasan Buatan
- Menggunakan Google Gemini API (ada batasan kuota gratis)
- Database hukum berbasis data yang dikurasi manual
- Untuk penggunaan production, pertimbangkan hosting dan scaling

---
---

**Selamat menggunakan!!!**

Last Updated: January 2026
#   s t k i - u a s - a 1 1 . 2 0 2 3 . 1 5 2 7 9 - a l f i a n - r i f q y - k u r n i a w a n 
 
 
