AI Scout Pro - Football Valuation System ⚽

Final Project Machine Learning (UAS)
Aplikasi berbasis Web untuk memprediksi nilai pasar (Market Value) pemain sepak bola secara real-time menggunakan algoritma Random Forest Regression.

📖 Deskripsi Proyek (Laporan Teknis)
Proyek ini bertujuan untuk membantu pencari bakat (scout) dan manajer tim sepak bola dalam mengestimasi harga wajar seorang pemain berdasarkan statistik teknis mereka. Sistem ini dibangun dengan pendekatan End-to-End Machine Learning, mulai dari pengolahan data mentah hingga deployment aplikasi web.

1. Dataset & Fitur
Sumber Data:Dataset Pemain FIFA 23 (Kaggle).
Fitur Input (X):Age, Overall, Potential, Wage, Pace, Shooting, Passing, Dribbling, Defending, Physic.
Target Output (y): Value EUR (Nilai Pasar dalam Euro).

2. Metodologi (Preprocessing)
Agar model akurat, dilakukan tahapan berikut pada `train.py`:
Filtering Data: Hanya menggunakan data FIFA 23 dan membuang posisi Kiper (GK) karena atribut teknis kiper berbeda drastis dengan pemain lapangan (outfield players).
Handling Missing Values: Mengisi data kosong menggunakan teknik Mean Imputation.
Data Splitting: Membagi data menjadi 80% Data Latih (Train) dan 20% Data Uji (Test).

3. Algoritma & Model
Algoritma:Random Forest Regressor.
Alasan Pemilihan:Algoritma ini merupakan metode ensemble yang tangguh terhadap overfitting dan sangat baik dalam menangani hubungan non-linear pada data statistik olahraga yang kompleks.
Evaluasi: Model dievaluasi menggunakan R² Score untuk mengukur seberapa akurat prediksi harga mendekati harga asli.

---

👤 Identitas Mahasiswa
Nama: Erick Faturahman
NIM: 2441057
Mata Kuliah: Machine Learning

---

⚠️ Catatan Penting (Dataset & Model)
Repository ini TIDAK MENYERTAKAN file dataset CSV dan file Model (`.pkl`) karena ukurannya melebihi batas upload GitHub (>100MB).
Agar aplikasi dapat berjalan, Anda WAJIB melakukan langkah instalasi manual di bawah ini.

---

📂 Struktur Project
Berikut adalah penjelasan komponen teknis dalam repository ini:

 `train.py` | (Otak AI) Script untuk membaca CSV, preprocessing, melatih model, dan menyimpan file `.pkl`. 
 `main.py` | (Backend) Server API menggunakan FastAPI. Bertugas memuat model dan melayani request prediksi. 
 `index.html` | (Frontend) Tampilan web interaktif (Cyberpunk Style). Tempat user input data. 
 `requirements.txt` | Daftar pustaka (library) Python yang dibutuhkan. 

---

🛠️ Cara Menjalankan (Installation Guide)

1. Persiapan Data (Wajib)
- Download repository ini.
- Download dataset FIFA 23 Players Data (file: `male_players (legacy).csv`) melalui link Google Drive berikut:
   👉 [https://drive.google.com/file/d/1qTFyEx0Mpom2tAgdSh9MSNgSXj7zeRq3/view]
- PENTING: Setelah didownload, simpan file `male_players (legacy).csv` ke dalam folder project ini (satu folder dengan `train.py`).

2. Install Library
Buka terminal di folder project, lalu jalankan:
pip install -r requirements.txt

3. Training Model
python train.py

4. Jalankan Server
Setelah model terbentuk, jalankan server API:
uvicorn main:app --reload

5. Buka Aplikasi
Buka browser (Chrome/Edge) dan akses alamat: http://127.0.0.1:8000

