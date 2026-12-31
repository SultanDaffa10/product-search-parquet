# Product Search & Filter: CSV vs Parquet

Aplikasi pencarian dan penyaringan data produk skala besar yang dikembangkan untuk membandingkan performa format penyimpanan **CSV dan Parquet** menggunakan **Pandas dan PySpark**.

Proyek ini merupakan bagian dari tugas akhir mata kuliah **Komputasi Paralel dan Terdistribusi**.

## 1. Deskripsi Proyek

Product Search & Filter merupakan aplikasi berbasis web yang memungkinkan pengguna mencari dan menyaring data produk dalam jumlah besar.

Aplikasi menggunakan dataset sintetis sebanyak 1.000.000 baris dengan lima atribut, yaitu:

- `id_produk`
- `nama_produk`
- `kategori`
- `provinsi`
- `harga`

Proyek ini membandingkan dua format penyimpanan data, yaitu CSV dan Parquet, serta dua metode pemrosesan, yaitu Pandas dan PySpark.

## 2. Tujuan

1. Mengimplementasikan pencarian dan penyaringan data produk skala besar.
2. Membandingkan waktu pemuatan data CSV dan Parquet.
3. Membandingkan performa Pandas dan PySpark.
4. Mengamati efisiensi ukuran penyimpanan CSV dan Parquet.
5. Menerapkan pemrosesan paralel menggunakan PySpark pada lingkungan lokal.

## 3. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman |
| Streamlit | Antarmuka aplikasi web |
| Pandas | Pengolahan data |
| PySpark | Pemrosesan data paralel |
| PyArrow | Konversi dan pembacaan Parquet |
| Plotly | Visualisasi hasil benchmark |

## 4. Struktur Folder

```text
product-search-parquet/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── produk.csv
│   └── produk.parquet
│
├── backend/
│   ├── data_loader.py
│   ├── search_engine.py
│   └── spark_processor.py
│
├── frontend/
│   ├── __init__.py
│   └── ui_components.py
│
├── conversion/
│   ├── generate_dataset.py
│   └── csv_ke_parquet.py
│
├── benchmarking/
│   ├── benchmark.py
│   └── hasil_benchmark.csv
│
├── visualization/
│   └── charts.py
│
└── docs/
    └── analisis_performa.md
```

## 5. Persyaratan Sistem

- Python 3.12
- Java yang kompatibel dengan versi PySpark yang digunakan
- pip
- Browser web modern

## 6. Instalasi

### A. Clone atau siapkan folder proyek

Buka terminal pada direktori proyek.

### B. Buat virtual environment

```bash
python -m venv .venv
```

Aktifkan virtual environment pada Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### C. Instal dependensi

```bash
pip install -r requirements.txt
```

## 7. Persiapan Dataset

Dataset yang digunakan berjumlah 1.000.000 baris dan dibuat secara sintetis.

Jika ingin membuat ulang dataset:

```bash
python conversion/generate_dataset.py
```

Selanjutnya, konversikan CSV menjadi Parquet:

```bash
python conversion/csv_ke_parquet.py
```

Hasil konversi disimpan pada direktori `data/`.

## 8. Menjalankan Aplikasi

Pastikan virtual environment sudah aktif, kemudian jalankan:

```bash
streamlit run app.py
```

Aplikasi dapat dibuka melalui alamat lokal yang ditampilkan oleh Streamlit di terminal.

## 9. Fitur Aplikasi

### Pencarian dan Filter Produk

Pengguna dapat melakukan:
- Pencarian berdasarkan nama produk.
- Penyaringan berdasarkan kategori.
- Penyaringan berdasarkan provinsi.
- Kombinasi pencarian dan filter.

### Pemilihan Format Data

Pengguna dapat memilih:
- CSV
- Parquet

### Pemilihan Metode Pemrosesan

Pengguna dapat memilih:
- Pandas
- PySpark

### Analisis Performa

Aplikasi menampilkan hasil benchmark untuk membandingkan:
- Waktu pemuatan dataset.
- Waktu pencarian produk.
- Total waktu pemrosesan.

## 10. Menjalankan Benchmark

Untuk melakukan pengujian performa:

```bash
python benchmarking/benchmark.py
```

Pengujian dilakukan sebanyak lima kali untuk setiap kombinasi format dan metode pemrosesan.

Hasil pengujian disimpan pada:

```text
benchmarking/hasil_benchmark.csv
```

## 11. Konsep Pemrosesan Paralel

PySpark dijalankan menggunakan konfigurasi:

```python
.master("local[*]")
```

Konfigurasi tersebut memungkinkan Spark menggunakan core prosesor yang tersedia pada komputer lokal untuk pemrosesan paralel.

Pengujian ini dilakukan pada satu komputer, bukan pada cluster multi-node.

## 12. Hasil dan Analisis

Hasil benchmark digunakan untuk mengevaluasi perbedaan performa antara CSV dan Parquet serta Pandas dan PySpark.

Analisis lebih lanjut dapat dilihat pada:

```text
docs/analisis_performa.md
```

Hasil pengujian merupakan hasil eksperimen pada lingkungan lokal dan dapat berbeda bergantung pada spesifikasi perangkat keras, kondisi sistem, serta cache.

## 13. Anggota Kelompok

- Sultan Daffa Erfan Perdana
- Asy Syifa Ainaya Zahra
- Dhiya Nailah Rizqya
- Ahmad Fauzi Ramadhan

---

**Mata Kuliah:** Komputasi Paralel dan Terdistribusi  
**Proyek:** Product Search & Filter — CSV vs Parquet