import re
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

# Inisialisasi Sastrawi di luar fungsi agar tidak berat saat loading
factory_stem = StemmerFactory()
stemmer = factory_stem.create_stemmer()

factory_stop = StopWordRemoverFactory()
stopword = factory_stop.create_stop_word_remover()

def clean_text(text):
    """
    Fungsi untuk melakukan Case Folding, Cleaning, Stopword Removal, dan Stemming.
    """
    if not isinstance(text, str):
        return ""
    
    # 1. Case Folding
    text = text.lower()
    
    # 2. Cleaning (Hapus angka dan tanda baca)
    text = re.sub(r'[^a-z\s]', '', text)
    
    # 3. Stopword Removal
    text = stopword.remove(text)
    
    # 4. Stemming
    text = stemmer.stem(text)
    
    return text