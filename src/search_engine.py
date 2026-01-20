import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.preprocessing import clean_text  # Import fungsi dari file sebelah

class LawSearchEngine:
    def __init__(self, data_path):
        # Load data saat class dipanggil
        try:
            self.df = pd.read_csv(data_path)
            # Lakukan preprocessing pada data database
            # Kita lakukan check agar tidak error jika data kosong
            if not self.df.empty and 'masalah' in self.df.columns:
                self.corpus = self.df['masalah'].apply(clean_text).tolist()
            else:
                self.corpus = []
        except FileNotFoundError:
            self.df = pd.DataFrame()
            self.corpus = []
            
        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = None

    def build_model(self):
        """Melatih model TF-IDF berdasarkan data yang ada"""
        if self.corpus:
            self.tfidf_matrix = self.vectorizer.fit_transform(self.corpus)
            return True
        return False

    def search(self, query, threshold=0.1, top_k=3):
        """Mencari dokumen yang mirip dengan query"""
        if self.tfidf_matrix is None:
            return []

        # 1. Preprocess query pengguna
        clean_query = clean_text(query)
        
        # 2. Ubah query jadi vektor
        query_vec = self.vectorizer.transform([clean_query])
        
        # 3. Hitung kemiripan (Cosine Similarity)
        cosine_sim = cosine_similarity(query_vec, self.tfidf_matrix)
        
        # 4. Urutkan hasil
        flatten_sim = cosine_sim.flatten()
        related_indices = flatten_sim.argsort()[::-1]
        
        results = []
        for i in related_indices[:top_k]:
            if flatten_sim[i] > threshold:
                results.append({
                    'pasal': self.df.iloc[i]['pasal'],
                    'isi': self.df.iloc[i]['isi_pasal'],
                    'hukuman': self.df.iloc[i]['hukuman'],
                    'solusi': self.df.iloc[i]['solusi'],
                    'score': flatten_sim[i]
                })
        return results