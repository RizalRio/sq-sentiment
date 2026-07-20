# 🚀 E-Commerce Sentiment Analysis Dashboard

Sebuah _micro-project_ (_side quest_) yang diselesaikan dalam waktu singkat untuk mendemonstrasikan _pipeline end-to-end_: mulai dari ekstraksi data mentah, inferensi _Machine Learning_ untuk NLP (Natural Language Processing), hingga penyajian data melalui RESTful API dan visualisasi _dashboard_ interaktif.

Proyek ini menggunakan dataset publik berupa ulasan pelanggan e-commerce berbahasa Indonesia dan memprosesnya menggunakan model bahasa AI secara lokal.

## 🛠️ Tech Stack

**Data & AI Pipeline:**

- **Python 3:** Bahasa utama untuk skrip pemrosesan data.
- **Pandas:** Untuk _Exploratory Data Analysis_ (EDA) dan manipulasi struktur CSV.
- **HuggingFace Transformers:** Menggunakan pre-trained model `w11wo/indonesian-roberta-base-sentiment-classifier` untuk klasifikasi sentimen teks bahasa Indonesia tanpa memerlukan koneksi API eksternal.

**Backend API:**

- **Golang:** Digunakan karena performa komputasi tinggi dan efisiensi memori.
- **Gin Framework:** Untuk membangun REST API dan menyajikan _static files_ secara secepat kilat.

**Frontend & Visualisasi:**

- **HTML5 & Vanilla JS:** Pendekatan _lightweight_ tanpa _build-tools_.
- **Tailwind CSS (CDN):** Untuk antarmuka _dashboard_ bergaya analitik (_dark mode_).
- **Chart.js (CDN):** Untuk visualisasi distribusi data interaktif.

## 🎨 UI/UX Design

Desain antarmuka dirancang dengan pendekatan _Analytical Minimalist_ agar metrik utama langsung terlihat oleh pengguna.

## 📁 Struktur Direktori (Monorepo)

```text
side-quest-sentiment/
├── data/
│   ├── tokopedia.csv             # Dataset mentah dari Kaggle
│   └── processed_data.json       # Output agregasi dari Python
├── ai_pipeline/
│   ├── requirements.txt          # Dependencies Python
│   └── processor.py              # Script ETL & NLP Inference
├── backend/
│   ├── main.go                   # Golang Gin API & Static Server
│   ├── go.mod
│   └── go.sum
└── frontend/
    └── index.html                # UI Dashboard Analytics

```

## ⚙️ Cara Menjalankan Proyek (Local Development)

Ikuti langkah-langkah berikut untuk menjalankan proyek ini di mesin lokal:

### 1. Eksekusi Data & AI Pipeline

Fase ini akan membaca file `data/tokopedia.csv`, memproses sentimennya, dan menghasilkan file `data/processed_data.json`.

```bash
cd ai_pipeline
pip install -r requirements.txt
python processor.py

```

_(Catatan: Proses ini memakan waktu beberapa menit tergantung pada CPU mesin, karena menjalankan model HuggingFace secara lokal)._

### 2. Jalankan Backend & Frontend

Fase ini akan mengangkat server Golang yang membaca file JSON dan menyajikannya bersama dengan UI _dashboard_.

```bash
cd backend
go run main.go

```

### 3. Akses Dashboard

Buka browser dan navigasikan ke:

- **Dashboard UI:** `http://localhost:8080/`
- **API Endpoint:** `http://localhost:8080/api/summary`

---

_Dibuat sebagai bagian dari eksplorasi Fullstack, Data Analyst, dan AI Engineering._
