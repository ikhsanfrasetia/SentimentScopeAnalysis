# 📊 NLP Sentiment Analysis Project

Proyek analisis sentimen ulasan produk menggunakan Python. Cocok untuk memahami opini pelanggan dari data teks ulasan.

## 🎯 Apa yang Bisa Dilakukan

- 🔍 **Analisis Sentimen Otomatis**: Deteksi apakah ulasan positif, negatif, atau netral
- 🎨 **Visualisasi Hasil**: Grafik batang distribusi sentimen + word cloud
- ⚙️ **Kustomisasi**: Atur threshold, gunakan kata kunci khusus, atau sesuaikan kolom dataset
- 📈 **Processing Massal**: Handle ribuan ulasan sekaligus
- 🐳 **Docker Support**: Jalankan tanpa setup environment

## 📁 Struktur Proyek

```
nlp_project/
├── 📂 data/
│   └── reviews.csv          # Dataset ulasan produk
├── 📂 output/               # Hasil analisis (otomatis dibuat)
├── 📂 scripts/
│   ├── main.py             # Script utama (jalankan ini!)
│   └── utils.py            # Fungsi helper
├── 📂 tests/
│   └── test_utils.py       # Test otomatis
├── 📄 requirements.txt     # Daftar package yang dibutuhkan
├── 📄 README.md           # Panduan ini
├── 🐳 Dockerfile          # Untuk Docker
└── 🐳 docker-compose.yml  # Konfigurasi Docker
```

## 🚀 Panduan Lengkap Penggunaan

### Langkah 1: Persiapan Environment

#### 1.1 Install Python
Pastikan Python 3.8+ terinstall. Cek dengan:
```bash
python --version
```

#### 1.2 Setup Virtual Environment
```bash
# Buat virtual environment
python -m venv .venv

# Aktifkan (Windows)
.venv\Scripts\activate

# Aktifkan (Linux/Mac)
source .venv/bin/activate
```

#### 1.3 Install Dependencies
```bash
pip install -r requirements.txt
```

#### 1.4 Download NLTK Data (untuk TextBlob)
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('averaged_perceptron_tagger')"
```

### Langkah 2: Siapkan Data

Dataset harus berupa file CSV. Script kini mendukung berbagai template kolom, termasuk:
- `Summary` + `Text`
- `review` saja
- `title` + `body`
- `comment`, `content`, `feedback`, dll.

Jika nama kolom berbeda, gunakan argumen berikut:
- `--summary-col`: Nama kolom ringkasan
- `--text-col`: Nama kolom teks panjang
- `--review-col`: Nama kolom review tunggal

**Contoh format CSV:**
```csv
Summary,Text
"Great product","This is an amazing product that exceeded my expectations."
```

**Contoh format tunggal:**
```csv
review
"This product is amazing and highly recommended."
```

### Langkah 3: Jalankan Analisis

#### 3.1 Analisis Dasar (Rekomendasi untuk pemula)
```bash
# Analisis 1000 ulasan pertama
python scripts/main.py --max-rows 1000
```

#### 3.2 Analisis Lengkap Dataset
```bash
# Proses semua data (bisa butuh waktu lama)
python scripts/main.py
```

#### 3.3 Dengan Kustomisasi Threshold
```bash
# Lebih ketat (kurangi false positive)
python scripts/main.py --threshold 0.2 --max-rows 1000

# Lebih longgar (tambah lebih banyak positive)
python scripts/main.py --threshold 0.05 --max-rows 1000
```

#### 3.4 Menggunakan Engine Sentimen yang Berbeda
```bash
# Gunakan engine default TextBlob
python scripts/main.py --engine textblob --max-rows 1000

# Gunakan engine VADER untuk analisis cepat dan robust
python scripts/main.py --engine vader --max-rows 1000

# Gunakan fast mode keyword-based untuk eksekusi lebih cepat
python scripts/main.py --engine fast --max-rows 1000
# alias singkat
python scripts/main.py --fast-mode --max-rows 1000
```

#### 3.5 Menggunakan Kata Kunci Khusus
```bash
# Gunakan keyword analysis (lebih realistis)
python scripts/main.py --use-custom-sentiment --max-rows 1000

# Dengan kata kunci custom
python scripts/main.py --use-custom-sentiment \
  --positive-words "excellent amazing perfect outstanding" \
  --negative-words "terrible awful horrible disappointing" \
  --max-rows 1000
```

### Langkah 4: Lihat Hasil

Setelah selesai, Anda akan dapat file di folder `output/`:

1. **`results.csv`** - Dataset asli + kolom sentimen
2. **`sentiment_chart.png`** - Grafik distribusi sentimen
3. **`wordcloud.png`** - Awan kata dari semua ulasan
4. **`analysis.log`** - Log detail proses

## 📊 Memahami Hasil Analisis

### Distribusi Sentimen
- **Positive**: Ulasan yang menunjukkan kepuasan
- **Negative**: Ulasan yang menunjukkan ketidakpuasan
- **Neutral**: Ulasan yang netral atau campuran

### Faktor yang Mempengaruhi
- **TextBlob**: Mesin default yang menggunakan objek `TextBlob` untuk analisis polaritas umum.
- **VADER**: Engine berbasis leksikon yang lebih cepat dan biasanya lebih baik untuk teks ulasan sosial, dengan skor kompaun untuk menentukan sentimen.
- **Fast Mode**: Analisis berbasis kata kunci yang paling cepat, cocok untuk dataset besar tetapi lebih sederhana dan kurang sensitif terhadap konteks.
- **Threshold**: Sensitivitas klasifikasi (0.0 = default, 0.1 = lebih ketat)
- **Custom Keywords**: Berdasarkan kata-kata yang Anda tentukan

## 🔧 Parameter Lengkap

```
usage: main.py [-h] [--input INPUT] [--output OUTPUT] [--chart CHART]
               [--wordcloud WORDCLOUD] [--summary-col SUMMARY_COL]
               [--text-col TEXT_COL] [--threshold THRESHOLD]
               [--use-custom-sentiment] [--positive-words POSITIVE_WORDS]
               [--negative-words NEGATIVE_WORDS] [--log-level LOG_LEVEL]
               [--max-rows MAX_ROWS] [--log-file LOG_FILE]

Argument Penting:
  --max-rows MAX_ROWS       Jumlah data untuk diproses (default: semua)
  --threshold THRESHOLD     Sensitivitas analisis (0.0-1.0, default: 0.0)
  --engine {textblob,vader,fast}
                           Sentiment engine to use (default: textblob)
  --fast-mode               Shortcut to use fast keyword-based sentiment analysis
  --use-custom-sentiment    Gunakan analisis berdasarkan kata kunci
  --positive-words WORDS    Kata-kata positif (pisah spasi)
  --negative-words WORDS    Kata-kata negatif (pisah spasi)
  --review-col REVIEW_COL   Review column name if dataset already has a single review column
  --log-level LEVEL         Level logging: DEBUG, INFO, WARNING, ERROR
```

## 🐳 Menggunakan Docker (Alternatif)

### Build dan Run
```bash
# Build image
docker build -t nlp-sentiment .

# Run dengan data lokal
docker run -v $(pwd)/data:/app/data -v $(pwd)/output:/app/output nlp-sentiment --max-rows 1000
```

### Dengan Docker Compose
```bash
docker-compose up
```

## 🧪 Testing

Jalankan test untuk memastikan semuanya bekerja:
```bash
python -m pytest tests/ -v
```

## ❓ Troubleshooting

### Error: "Module not found"
```bash
pip install -r requirements.txt
```

### Error: "Encoding issues"
Dataset menggunakan encoding selain UTF-8. Script otomatis handle ini.

### Error: "Memory error"
Gunakan `--max-rows` untuk proses subset data.

### Hasil tidak sesuai ekspektasi
- Coba ubah `--threshold`
- Atau gunakan `--use-custom-sentiment` dengan kata kunci Anda

## 📈 Tips untuk Hasil Terbaik

1. **Mulai Kecil**: Gunakan `--max-rows 1000` dulu
2. **Sesuaikan Threshold**: Coba 0.1, 0.2, 0.3 untuk lihat perbedaannya
3. **Custom Keywords**: Lebih akurat untuk domain spesifik
4. **Cek Log**: Lihat `analysis.log` untuk detail proses

## 🤝 Contributing

1. Fork project
2. Buat branch fitur baru
3. Test perubahan Anda
4. Commit dan push
5. Buat Pull Request

---

**🎉 Selamat mencoba! Jika ada pertanyaan, lihat file `analysis.log` untuk detail error.**
```

## Output

Setelah menjalankan analisis, Anda akan mendapatkan:

1. **results.csv**: Dataset asli + kolom sentimen
2. **sentiment_chart.png**: Bar chart distribusi sentimen
3. **wordcloud.png**: Word cloud dari semua ulasan
4. **analysis.log**: Log file proses analisis

## Testing

Jalankan unit tests:
```bash
python -m pytest tests/
```

Atau jalankan test spesifik:
```bash
python tests/test_utils.py
```

## Docker

### Build dan Run dengan Docker
```bash
# Build image
docker build -t nlp-sentiment .

# Run container
docker run -v $(pwd)/data:/app/data -v $(pwd)/output:/app/output nlp-sentiment
```

### Dengan Docker Compose
```bash
docker-compose up
```

## Contoh Output

```
2024-01-15 10:30:00 - INFO - Loading data from data/reviews.csv
2024-01-15 10:30:01 - INFO - Loaded 10000 records
2024-01-15 10:30:01 - INFO - Preprocessing reviews...
2024-01-15 10:30:02 - INFO - Analyzing sentiments...
2024-01-15 10:30:05 - INFO - Sentiment distribution:
2024-01-15 10:30:05 - INFO -   Positive: 6500
2024-01-15 10:30:05 - INFO -   Negative: 2500
2024-01-15 10:30:05 - INFO -   Neutral: 1000
2024-01-15 10:30:05 - INFO - Analysis completed successfully!
```

## Troubleshooting

### Error: "No module named 'textblob'"
Pastikan dependencies terinstall:
```bash
pip install -r requirements.txt
```

### Error: "File not found"
Pastikan file `data/reviews.csv` ada atau gunakan `--input` untuk path lain.

### Memory Error
Untuk dataset besar, tambahkan `--log-level WARNING` untuk mengurangi output log.

## Contributing

1. Fork repository
2. Buat branch fitur baru
3. Commit perubahan
4. Push ke branch
5. Buat Pull Request

## License

MIT License - lihat file LICENSE untuk detail.

# Menjalankan Script

# Untuk pemula - analisis dasar
python scripts/main.py --max-rows 1000

# Dengan kustomisasi threshold
python scripts/main.py --threshold 0.2 --max-rows 1000

# Menggunakan kata kunci khusus
python scripts/main.py --use-custom-sentiment --max-rows 1000

# Dataset dengan kolom judul dan ulasan
python scripts/main.py --input data/new_reviews.csv --summary-col Judul --text-col Ulasan --max-rows 1000

# Dataset dengan satu kolom review
python scripts/main.py --input data/new_reviews.csv --review-col review --max-rows 1000