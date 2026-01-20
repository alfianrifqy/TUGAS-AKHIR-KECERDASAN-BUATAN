import google.generativeai as genai

# Masukkan API Key kamu di sini
GOOGLE_API_KEY = "AIzaSyCiPsPl4B7fdFTg2kU7JVzoBXPj7qdGW88"

genai.configure(api_key=GOOGLE_API_KEY)

print("--- SEDANG MENGHUBUNGI GOOGLE ---")
try:
    # Minta daftar model yang tersedia
    available_models = []
    for m in genai.list_models():
        # Kita hanya cari model yang bisa generate text (generateContent)
        if 'generateContent' in m.supported_generation_methods:
            print(f"DITEMUKAN: {m.name}")
            available_models.append(m.name)
            
    if not available_models:
        print("\n[!] TIDAK ADA MODEL YANG DITEMUKAN.")
        print("Kemungkinan API Key salah atau belum diaktifkan di Google AI Studio.")
    else:
        print(f"\n[OK] Ada {len(available_models)} model yang siap dipakai.")

except Exception as e:
    print(f"\n[ERROR] Terjadi kesalahan koneksi:\n{e}")