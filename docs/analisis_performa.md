# Analisis Performa Product Search & Filter: CSV vs Parquet

## 1. Pendahuluan

Dokumen ini membahas hasil pengujian performa aplikasi Product Search & Filter dalam melakukan pemuatan (*loading*), pencarian (*searching*), dan penyaringan data produk menggunakan dua format penyimpanan, yaitu CSV dan Parquet.

Pengujian dilakukan dengan membandingkan dua metode pemrosesan data, yaitu Pandas dan PySpark. Tujuannya adalah mengetahui perbedaan performa masing-masing kombinasi dalam mengolah dataset berukuran besar.

## 2. Spesifikasi Dataset

Dataset yang digunakan merupakan dataset sintetis yang dibuat untuk kebutuhan eksperimen proyek.

| Informasi | Keterangan |
|---|---|
| Nama dataset | Data Produk |
| Jumlah data | 1.000.000 baris |
| Jumlah kolom | 5 kolom |
| Format penyimpanan | CSV dan Parquet |
| Format kompresi Parquet | Snappy |
| Library pemrosesan | Pandas dan PySpark |

Atribut dataset terdiri dari:

1. `id_produk`: Identitas unik produk.
2. `nama_produk`: Nama produk.
3. `kategori`: Kategori produk.
4. `provinsi`: Wilayah asal produk.
5. `harga`: Harga produk.

## 3. Perbandingan Ukuran File CSV dan Parquet

Konversi dataset dilakukan dari format CSV ke Parquet menggunakan Pandas dan PyArrow dengan kompresi Snappy.

Hasil konversi menunjukkan:

| Format | Ukuran |
|---|---:|
| CSV | 48,81 MB |
| Parquet | 11,67 MB |

Penghematan ukuran dihitung menggunakan rumus:

**Persentase penghematan:**

(48,81 - 11,67) / 48,81 × 100% = 76,09%

Berdasarkan hasil tersebut, format Parquet mampu mengurangi ukuran penyimpanan sekitar 76,09% dibandingkan CSV.

Hal ini menunjukkan bahwa Parquet lebih efisien dalam penggunaan ruang penyimpanan pada dataset yang diuji.

## 4. Metodologi Pengujian

Pengujian performa dilakukan menggunakan empat kombinasi berikut:

1. CSV dengan Pandas.
2. CSV dengan PySpark.
3. Parquet dengan Pandas.
4. Parquet dengan PySpark.

Setiap kombinasi diuji sebanyak lima kali. Nilai yang digunakan dalam analisis merupakan rata-rata dari kelima pengujian tersebut.

### Skenario pencarian

Pengujian pencarian menggunakan kriteria yang sama pada seluruh kombinasi:

- Kata kunci: `Laptop`
- Kategori: `Elektronik`
- Provinsi: `Jawa Barat`

Seluruh kombinasi menghasilkan 2.026 produk yang sesuai dengan kriteria pencarian.

### Parameter pengukuran

Parameter yang diukur meliputi:

- **Loading Time:** Waktu yang diperlukan untuk membaca dataset.
- **Search Time:** Waktu yang diperlukan untuk melakukan pencarian dan penyaringan data.
- **Total Time:** Jumlah waktu loading dan pencarian.

## 5. Hasil Pengujian Benchmark

Berikut merupakan hasil rata-rata pengujian dari lima percobaan.

| Format | Metode | Loading (detik) | Search (detik) | Total (detik) |
|---|---|---:|---:|---:|
| CSV | Pandas | 0,1960 | 0,1605 | 0,3565 |
| CSV | PySpark | 3,9900 | 2,4288 | 6,4187 |
| Parquet | Pandas | 0,2017 | 0,2562 | 0,4579 |
| Parquet | PySpark | 0,6941 | 0,6803 | 1,3744 |

### 5.1 Analisis Loading Time

Berdasarkan hasil pengujian, kombinasi CSV dengan Pandas memiliki waktu pemuatan paling cepat, yaitu sekitar 0,1960 detik.

Sementara itu, PySpark membutuhkan waktu lebih lama ketika membaca CSV, yaitu sekitar 3,9900 detik.

Namun, ketika menggunakan Parquet, waktu pemuatan PySpark turun menjadi sekitar 0,6941 detik.

Hal ini menunjukkan bahwa Parquet memberikan keuntungan terhadap proses pembacaan data menggunakan PySpark.

### 5.2 Analisis Search Time

Pada proses pencarian, Pandas dengan CSV memperoleh waktu tercepat sebesar 0,1605 detik.

PySpark dengan CSV membutuhkan waktu 2,4288 detik, sedangkan PySpark dengan Parquet membutuhkan waktu 0,6803 detik.

Hasil tersebut menunjukkan bahwa penggunaan Parquet juga membantu mempercepat proses pencarian menggunakan PySpark.

### 5.3 Analisis Total Time

Total waktu merupakan gabungan waktu pemuatan dataset dan pencarian produk.

Berdasarkan hasil pengujian:

- CSV dengan Pandas membutuhkan 0,3565 detik.
- CSV dengan PySpark membutuhkan 6,4187 detik.
- Parquet dengan Pandas membutuhkan 0,4579 detik.
- Parquet dengan PySpark membutuhkan 1,3744 detik.

Kombinasi CSV dengan Pandas menjadi yang tercepat dalam pengujian ini.

Namun, jika dibandingkan khusus pada metode PySpark, penggunaan Parquet menghasilkan waktu pemrosesan yang jauh lebih rendah dibandingkan CSV.

Total waktu PySpark turun dari 6,4187 detik menjadi 1,3744 detik, atau sekitar 4,67 kali lebih cepat.

## 6. Pembahasan

Hasil pengujian menunjukkan bahwa tidak ada satu kombinasi yang selalu memberikan performa terbaik dalam seluruh kondisi.

### 6.1 Pandas dibandingkan PySpark

Pandas menunjukkan performa lebih cepat pada dataset yang digunakan dalam eksperimen ini.

Hal tersebut dapat terjadi karena Pandas memproses data secara langsung menggunakan struktur DataFrame di memori, sedangkan PySpark memiliki overhead tambahan, seperti inisialisasi Spark, pengelolaan task, dan eksekusi pemrosesan.

Pada dataset satu juta baris dan lingkungan pemrosesan lokal, overhead PySpark dapat lebih besar dibandingkan keuntungan pemrosesan paralelnya.

### 6.2 CSV dibandingkan Parquet

CSV merupakan format teks yang sederhana, sedangkan Parquet merupakan format penyimpanan kolumnar.

Parquet memiliki beberapa keunggulan, antara lain:

- Penyimpanan data lebih efisien.
- Mendukung kompresi data.
- Mendukung pembacaan berdasarkan kolom.
- Cocok untuk kebutuhan analisis data berskala besar.

Dalam eksperimen ini, Parquet memberikan peningkatan performa yang cukup signifikan ketika digunakan bersama PySpark.

Namun, pada Pandas, CSV justru memperoleh waktu total yang lebih cepat. Hal ini menunjukkan bahwa keunggulan format penyimpanan juga dipengaruhi oleh metode pemrosesan dan karakteristik pengujian.

### 6.3 Penerapan Pemrosesan Paralel

Proyek ini menggunakan PySpark dengan konfigurasi:

`master("local[*]")`

Konfigurasi tersebut memungkinkan Spark menggunakan core CPU yang tersedia pada satu komputer untuk menjalankan pemrosesan secara paralel.

Dengan demikian, implementasi ini merupakan simulasi pemrosesan paralel dalam lingkungan lokal, bukan pengujian sistem terdistribusi menggunakan beberapa komputer atau node.

## 7. Keterbatasan Pengujian

Beberapa keterbatasan dalam eksperimen ini adalah:

1. Dataset yang digunakan merupakan data sintetis, bukan data transaksi dari sistem e-commerce sebenarnya.
2. Pengujian dilakukan dalam lingkungan lokal pada satu komputer.
3. PySpark memiliki overhead inisialisasi dan eksekusi yang dapat memengaruhi hasil pengukuran.
4. Jumlah pengulangan pengujian masih terbatas, yaitu lima kali untuk setiap kombinasi.
5. Waktu pengukuran dapat dipengaruhi oleh kondisi perangkat, penggunaan memori, cache, dan proses lain yang berjalan.

Oleh karena itu, hasil pengujian ini tidak dapat digeneralisasikan sebagai kesimpulan bahwa satu metode selalu lebih cepat untuk semua ukuran dan karakteristik dataset.

## 8. Kesimpulan

Berdasarkan hasil eksperimen, dapat disimpulkan bahwa:

1. Parquet berhasil mengurangi ukuran dataset dari 48,81 MB menjadi 11,67 MB, dengan penghematan sekitar 76,09%.
2. Pandas dengan CSV memperoleh waktu total tercepat, yaitu sekitar 0,3565 detik.
3. PySpark dengan Parquet memiliki performa lebih baik dibandingkan PySpark dengan CSV, dengan peningkatan kecepatan total sekitar 4,67 kali.
4. Penggunaan Parquet memberikan keuntungan dalam efisiensi penyimpanan dan pembacaan data menggunakan PySpark.
5. Performa pemrosesan dipengaruhi oleh format penyimpanan, metode pemrosesan, ukuran dataset, dan lingkungan eksekusi.

Secara keseluruhan, eksperimen ini menunjukkan bahwa pemilihan format penyimpanan dan metode pemrosesan harus disesuaikan dengan kebutuhan sistem. CSV dan Pandas dapat memberikan performa yang baik untuk skenario pengujian lokal ini, sedangkan Parquet memberikan keuntungan yang lebih terlihat ketika digunakan bersama PySpark.

---

**Dokumen:** Analisis Performa Product Search & Filter  
**Mata Kuliah:** Komputasi Paralel dan Terdistribusi  
**Metode:** Perbandingan CSV, Parquet, Pandas, dan PySpark