import pandas as pd
from transformers import pipeline
import json

def process_data():
    print("1. Membaca dataset Tokopedia...")
    # Sesuaikan nama file dan perhatikan delimiter CSV-nya
    df = pd.read_csv('../data/tokopedia_reviews_2025.csv')
    
    # Ambil kolom yang relevan (misal kolom teks ulasan bernama 'Review')
    # Sesuaikan 'Review' dengan nama kolom asli di Kaggle
    df = df[['review_text']].dropna()

    # TIPS EKSEKUSI 1 MALAM: Ambil 500-1000 baris acak saja agar 
    # proses AI selesai dalam hitungan menit, bukan berjam-jam.
    df_sample = df.sample(n=500, random_state=42).reset_index(drop=True)

    print("2. Memuat Model NLP Bahasa Indonesia...")
    # Menggunakan model bahasa Indonesia ringan dari HuggingFace
    nlp_model = pipeline(
        "text-classification", 
        model="w11wo/indonesian-roberta-base-sentiment-classifier"
    )

    print("3. Memprediksi Sentimen (ini butuh waktu beberapa menit)...")
    results = []
    positive_count, negative_count, neutral_count = 0, 0, 0

    for index, row in df_sample.iterrows():
        text = str(row['review_text'])
        # Batasi panjang karakter agar model tidak error memproses teks terlalu panjang
        text_truncated = text[:512] 
        
        try:
            prediction = nlp_model(text_truncated)[0]
            label = prediction['label'].lower() # output: 'positive', 'negative', atau 'neutral'
            
            if label == 'positive':
                positive_count += 1
            elif label == 'negative':
                negative_count += 1
            else:
                neutral_count += 1
                
            results.append({
                "id": index + 1,
                "text": text,
                "sentiment": label
            })
        except Exception as e:
            continue

    print("4. Merekap dan menyimpan data (ETL)...")
    summary = {
        "total_reviews": len(results),
        "sentiment_breakdown": {
            "positive": positive_count,
            "negative": negative_count,
            "neutral": neutral_count
        },
        # Ambil 5 ulasan negatif terbaru untuk ditampilkan di dashboard
        "latest_negative_reviews": [r for r in results if r['sentiment'] == 'negative'][:5]
    }

    # Simpan sebagai JSON
    with open('../data/processed_data.json', 'w') as f:
        json.dump(summary, f, indent=4)
        
    print("Selesai! File processed_data.json siap dibaca oleh Backend Go.")

if __name__ == "__main__":
    process_data()