# Customer Segmentation with K-Means & Flask

**Pengembang:**
- **Nama:** Muhammad Hendri Adi Fardana
- **NIM:** `1204220127`
- **Mata Kuliah:** Data Mining — S1 Sistem Informasi, Telkom University Surabaya

---

## Ringkasan & Highlight Proyek

Aplikasi web berbasis **Flask** untuk segmentasi pelanggan menggunakan model **K-Means Clustering** (`n_clusters=5`, `init='k-means++'`) pada fitur `Age`, `Annual Income (k$)`, dan `Spending Score (1-100)` dari dataset *Mall Customers* (`200` data).

- **Eksplorasi & Pemodelan:** Melakukan analisis korelasi (*heatmap*), evaluasi *Elbow Method* (WCSS), visualisasi klaster 3D, dan menyimpan model terlatih ke `save_model/kmeans_model.pkl` menggunakan `joblib`.
- **Prediksi & Visualisasi Web:** Menerima input pengguna melalui formulir web (`/`), memprediksi klaster pelanggan (`/predict`), serta menghasilkan *scatter plot* klaster (`static/plot.png`) yang ditampilkan pada halaman hasil.
- **Tautan Proyek:**
  - **Repository:** `https://github.com/hendriil/datmin_task_praktikum2`
  - **Dataset:** `https://www.kaggle.com/code/karnikakapoor/customer-segmentation-clustering/input`

## Struktur Proyek

```text
├── model/
│   └── app.ipynb
├── save_model/
│   └── kmeans_model.pkl
├── static/
│   ├── plot.png
│   └── style.css
├── templates/
│   ├── form.html
│   └── result.html
├── app.py
├── Mall_Customers.csv
└── requirements.txt
```

- `model/app.ipynb` — *Notebook* EDA, perhitungan WCSS (*Elbow*), pelatihan K-Means, dan penyimpanan model `kmeans_model.pkl`.
- `save_model/kmeans_model.pkl` — Model K-Means tersimpan yang dimuat oleh aplikasi Flask.
- `app.py` — Aplikasi Flask dengan *route* `/` (form input) dan `/predict` (prediksi klaster & pembuatan `static/plot.png`).
- `templates/form.html` & `templates/result.html` — Template HTML untuk input data pelanggan dan tampilan hasil klasterisasi.
- `static/style.css` & `static/plot.png` — Gaya antarmuka dan gambar visualisasi klaster.
- `Mall_Customers.csv` & `requirements.txt` — Dataset pelanggan dan daftar dependensi proyek.

## Cara Menjalankan

1. Pasang dependensi dari `requirements.txt` (atau pastikan `flask`, `numpy`, `pandas`, `matplotlib`, `seaborn`, `scikit-learn`, dan `joblib` terpasang):
   ```bash
   pip install -r requirements.txt
   ```
2. Pastikan berkas `save_model/kmeans_model.pkl` dan `Mall_Customers.csv` berada pada direktori kerja yang sesuai dengan `app.py`.
3. Jalankan aplikasi Flask:
   ```bash
   python app.py
   ```
4. Akses aplikasi di peramban pada `http://127.0.0.1:5000`.