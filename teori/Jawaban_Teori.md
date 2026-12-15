# Jawaban Soal Teori — Pertemuan ke-11

**Topik:** Pengolahan dan Visualisasi Data Menggunakan NumPy, Pandas, Matplotlib/Seaborn

- **Nama:** Fakhry Ahmad Fauzan
- **NPM:** 20241320038

---

## 1. Perbedaan list Python dan NumPy array

| Aspek | List Python | NumPy array (`ndarray`) |
|---|---|---|
| Tipe data | Heterogen: satu list boleh berisi campuran int, str, objek, bahkan list lain | Homogen: semua elemen satu tipe data (`dtype`) yang sama, misalnya semua `float64` |
| Penyimpanan | Array of pointer ke objek Python yang tersebar di memori; tiap elemen punya overhead objek | Blok memori kontigu berisi nilai mentah bertipe tetap, jauh lebih hemat |
| Operasi | Operasi aritmetika per elemen harus memakai loop atau list comprehension; `list1 + list2` berarti menggabungkan (concatenate), bukan menjumlahkan elemen | Mendukung operasi vektor element-wise (`a + b`, `a * 2`, `np.sqrt(a)`), broadcasting, operasi matriks, fungsi statistik (`mean`, `std`, `sum`) secara bawaan |
| Dimensi | List bersarang untuk data multidimensi, bentuknya tidak wajib seragam | Multidimensi sejati dengan `shape` yang tegas, mendukung slicing dan indexing multidimensi |

Operasi vektor NumPy lebih cepat daripada loop Python karena tiga hal. Pertama, loop-nya berjalan di kode C yang terkompilasi, bukan interpreter Python yang mengeksekusi bytecode per iterasi. Kedua, datanya homogen dan kontigu sehingga CPU dapat memprosesnya secara berurutan dan memanfaatkan instruksi SIMD (memproses beberapa angka sekaligus). Ketiga, tidak ada overhead pembuatan dan pengecekan tipe objek Python untuk setiap elemen. Hasilnya, operasi atas jutaan elemen bisa puluhan sampai ratusan kali lebih cepat dibanding loop Python biasa.

## 2. Broadcasting dalam NumPy

Broadcasting adalah mekanisme NumPy untuk melakukan operasi aritmetika pada array yang bentuknya (shape) berbeda, dengan cara "meregangkan" array yang lebih kecil secara virtual agar ukurannya cocok dengan array yang lebih besar, tanpa benar-benar menyalin datanya di memori.

Contoh: menambahkan vektor baris ke setiap baris matriks.

```python
import numpy as np

matriks = np.array([[1, 2, 3],
                    [4, 5, 6]])      # shape (2, 3)
vektor  = np.array([10, 20, 30])     # shape (3,)

hasil = matriks + vektor
# [[11, 22, 33],
#  [14, 25, 36]]
```

Aturan broadcasting: kedua shape dibandingkan dari dimensi paling kanan. Dua dimensi dianggap kompatibel apabila (a) ukurannya sama, atau (b) salah satunya berukuran 1, atau (c) salah satu array tidak memiliki dimensi tersebut (dianggap berukuran 1). Dimensi berukuran 1 akan diregangkan mengikuti ukuran dimensi pasangannya. Pada contoh di atas, shape `(3,)` diperlakukan sebagai `(1, 3)`, lalu baris tunggalnya diregangkan menjadi 2 baris mengikuti shape `(2, 3)`. Jika ada dimensi yang tidak kompatibel (misalnya `(2, 3)` dengan `(4,)`), NumPy menimbulkan `ValueError`. Contoh pemanfaatan lain: normalisasi data `(data - data.mean(axis=0)) / data.std(axis=0)` dan menambahkan skalar ke seluruh array.

## 3. Perbedaan `.loc[]` dan `.iloc[]` pada Pandas

- `.loc[]` memilih data berdasarkan **label** indeks dan nama kolom. Rentang pada `.loc` bersifat inklusif di kedua ujung: `df.loc[0:2]` mengambil label 0, 1, dan 2.
- `.iloc[]` memilih data berdasarkan **posisi** integer (0-based) seperti indexing list Python. Rentang pada `.iloc` bersifat eksklusif di ujung kanan: `df.iloc[0:2]` mengambil baris posisi 0 dan 1.

Kapan menggunakan masing-masing: gunakan `.loc` ketika indeks DataFrame bermakna, misalnya indeks berupa NIM, kode produk, atau tanggal, dan ketika memilih kolom berdasarkan namanya, termasuk untuk filtering boolean yang umum ditulis `df.loc[df["Gaji"] > 10_000_000, "Nama"]`. Gunakan `.iloc` ketika yang dimaksud benar-benar urutan posisi, misalnya mengambil 10 baris pertama `df.iloc[:10]` atau baris terakhir `df.iloc[-1]`, terlepas dari label indeksnya.

Risiko penggunaan yang salah: hasil bisa diam-diam berbeda dari yang dimaksud (silent error). Contohnya setelah DataFrame difilter atau diurutkan, label indeks tidak lagi sama dengan posisinya; `df.loc[0]` bisa menimbulkan `KeyError` bila label 0 sudah terbuang, atau mengambil baris yang salah bila label 0 masih ada tetapi posisinya sudah berubah. Sebaliknya `df.iloc[20241320038]` untuk mencari NIM jelas keliru karena iloc menafsirkannya sebagai posisi. Kesalahan rentang inklusif vs eksklusif juga sering menyebabkan kelebihan atau kekurangan satu baris data.

## 4. Pola split-apply-combine pada GroupBy Pandas

GroupBy Pandas mengikuti pola **split-apply-combine**:

1. **Split** — DataFrame dipecah menjadi kelompok-kelompok berdasarkan nilai kolom kunci, misalnya kolom `Departemen`.
2. **Apply** — fungsi diterapkan ke setiap kelompok secara terpisah, misalnya menghitung rata-rata `Gaji`, jumlah baris, atau fungsi kustom melalui `agg()`/`apply()`.
3. **Combine** — hasil dari tiap kelompok digabungkan kembali menjadi satu DataFrame/Series ringkasan, dengan nilai kunci kelompok sebagai indeks.

Pola ini ekuivalen dengan klausa `GROUP BY` dalam SQL: kolom pada `GROUP BY` adalah kunci split, fungsi agregat SQL (`AVG`, `SUM`, `COUNT`) adalah tahap apply, dan result set-nya adalah hasil combine. Perbedaannya, GroupBy Pandas lebih fleksibel karena fungsi apply bisa berupa fungsi Python apa pun dan hasilnya bisa langsung dipakai untuk operasi lanjutan (misalnya `transform()` untuk mengembalikan nilai agregat ke baris asal), sedangkan SQL terbatas pada fungsi agregat yang disediakan database.

Contoh ekuivalensi — rata-rata gaji per departemen:

```sql
SELECT Departemen, AVG(Gaji) AS RataRataGaji
FROM karyawan
GROUP BY Departemen;
```

```python
df.groupby("Departemen")["Gaji"].mean()
```

## 5. Empat tipe join pada `pd.merge()`

| Tipe join | Baris yang dipertahankan | Kapan digunakan dalam Sistem Informasi |
|---|---|---|
| `inner` | Hanya baris yang kuncinya cocok di kedua tabel | Analisis yang hanya valid untuk data lengkap, misalnya menghitung IPK hanya dari mahasiswa yang punya data nilai |
| `left` | Semua baris tabel kiri; kolom kanan kosong (NaN) bila tidak ada pasangan | Tabel kiri adalah data utama yang tidak boleh hilang, misalnya daftar semua mahasiswa digabung nilai (mahasiswa tanpa nilai tetap tampil dan ketahuan) |
| `right` | Semua baris tabel kanan; kolom kiri kosong bila tidak ada pasangan | Kebalikan left, dipakai bila tabel kanan yang menjadi data utama; dalam praktik biasanya urutan tabel ditukar lalu memakai left agar lebih mudah dibaca |
| `outer` | Semua baris dari kedua tabel; bagian yang tidak berpasangan diisi NaN | Rekonsiliasi/audit data untuk menemukan ketidaksesuaian dua sumber, misalnya membandingkan data transaksi sistem lama dan sistem baru untuk mencari record yang hanya ada di salah satu sisi |

Pemilihan tipe join menentukan apakah data yang tidak berpasangan dibuang diam-diam (inner) atau tetap terlihat untuk ditindaklanjuti (left/outer). Untuk data operasional SI, left join dari tabel master adalah pilihan paling aman secara default, sedangkan outer join tepat untuk keperluan audit kualitas data.

## 6. Tiga strategi menangani missing values

1. **Deletion** — menghapus baris (atau kolom) yang mengandung nilai kosong, misalnya `df.dropna()`. Cocok bila jumlah missing kecil dan terjadi secara acak sehingga penghapusan tidak menimbulkan bias berarti, atau bila kolom yang kosong adalah kolom kunci yang tidak bisa ditebak nilainya. Risikonya: kehilangan data dan bias bila missing tidak acak.
2. **Imputation** — mengisi nilai kosong dengan nilai pengganti, misalnya mean/median/modus kolom, nilai konstan, forward-fill untuk data time-series, atau model prediksi. Cocok bila barisnya tetap dibutuhkan (misalnya untuk model machine learning yang tidak menerima NaN) dan pola datanya memungkinkan tebakan yang wajar. Median lebih aman daripada mean untuk data yang miring (skewed). Risikonya: nilai isian adalah tebakan sehingga bisa mengecilkan varians dan menyembunyikan masalah kualitas data.
3. **Flagging** — menandai keberadaan missing sebagai informasi tersendiri, misalnya menambah kolom boolean `gaji_kosong = df["Gaji"].isna()`, sering digabung dengan imputation. Cocok bila fakta "data ini kosong" itu sendiri bermakna secara bisnis, misalnya kolom keluhan pelanggan yang kosong berarti tidak ada keluhan, atau data kosong mengindikasikan kegagalan proses penginputan yang perlu dimonitor.

Dalam praktik ketiganya sering dikombinasikan: kolom kunci yang kosong dihapus barisnya, kolom numerik diimputasi median, dan kolom penting diberi flag agar analis sadar mana data asli dan mana hasil isian.

## 7. Perbedaan Matplotlib dan Seaborn

| Aspek | Matplotlib | Seaborn |
|---|---|---|
| Level abstraksi | Rendah (low-level): pengguna mengatur sendiri figure, axes, garis, label, legenda | Tinggi (high-level): dibangun di atas Matplotlib, satu perintah menghasilkan plot statistik yang sudah rapi |
| Kemudahan penggunaan | Fleksibel penuh tetapi kode lebih panjang untuk hasil yang bagus | Ringkas, terintegrasi langsung dengan DataFrame Pandas (cukup menyebut nama kolom), tema dan palet warna bawaan yang estetis |
| Jenis plot | Plot dasar yang sangat umum: line, scatter, bar, histogram, pie, contour, 3D | Plot statistik: box plot, violin plot, heatmap, pairplot, distribusi (histplot/kdeplot), regresi (regplot), kategorikal (barplot, countplot) lengkap dengan agregasi dan confidence interval otomatis |

Kapan menggunakan masing-masing: gunakan Seaborn untuk eksplorasi data (EDA) dan visualisasi statistik dari DataFrame karena cepat dan hasilnya informatif. Gunakan Matplotlib ketika butuh kontrol penuh atas tampilan, plot kustom yang tidak disediakan Seaborn, dashboard multi-panel yang rumit, atau anotasi detail. Dalam praktik keduanya dipakai bersamaan: plot dibuat dengan Seaborn, lalu disempurnakan (judul, label, layout) dengan fungsi Matplotlib.

## 8. Perbedaan box plot dan violin plot

Box plot merangkum distribusi data dengan lima angka: nilai minimum (atau batas bawah whisker), kuartil pertama (Q1), median, kuartil ketiga (Q3), dan maksimum (batas atas whisker), ditambah titik-titik outlier di luar whisker. Informasi yang ditunjukkan adalah posisi tengah, sebaran (IQR), kemiringan kasar, dan outlier.

Violin plot menunjukkan semua informasi box plot (biasanya mini box plot digambar di dalamnya) **ditambah** estimasi kepadatan distribusi (kernel density) yang digambar simetris menyerupai bentuk biola. Lebar violin pada suatu nilai menunjukkan seberapa banyak data terkumpul di sekitar nilai tersebut.

Violin plot lebih informatif ketika bentuk distribusi penting, terutama distribusi multimodal (dua atau lebih puncak) yang sama sekali tidak terlihat pada box plot — dua kelompok data bisa punya box plot identik padahal distribusinya sangat berbeda. Violin plot juga lebih baik untuk melihat di mana data benar-benar terkonsentrasi. Sebaliknya box plot lebih ringkas dan lebih mudah dibaca untuk membandingkan banyak kelompok sekaligus, serta lebih jujur untuk data berjumlah kecil karena KDE pada violin bisa memberi kesan palsu tentang bentuk distribusi.

## 9. Kegunaan heatmap korelasi dalam EDA

Heatmap korelasi memvisualisasikan matriks korelasi antarvariabel numerik (umumnya korelasi Pearson, `df.corr()`) dalam bentuk kotak-kotak berwarna, sehingga pola hubungan antarvariabel yang banyak bisa dilihat sekilas tanpa membaca tabel angka satu per satu.

Interpretasi nilai korelasi (rentang -1 sampai 1):

- **Positif** (mendekati 1): kedua variabel cenderung naik bersama; misalnya jam belajar dan nilai ujian.
- **Negatif** (mendekati -1): satu variabel naik, yang lain cenderung turun; misalnya harga produk dan jumlah penjualan.
- **Nol** (mendekati 0): tidak ada hubungan linear yang berarti antara kedua variabel.

Contoh insight yang dapat diperoleh: menemukan variabel yang sangat berkorelasi dengan target sehingga layak dijadikan fitur prediksi; menemukan dua variabel yang hampir duplikat (korelasi mendekati 1) sehingga salah satunya bisa dibuang untuk menghindari multikolinearitas; dan menemukan hubungan tak terduga, misalnya diskon besar ternyata berkorelasi negatif dengan total pendapatan. Perlu diingat korelasi hanya mengukur hubungan linear dan tidak membuktikan sebab-akibat.

## 10. Tahapan pipeline pengolahan data end-to-end

| Tahapan | Kegiatan | Library yang sesuai |
|---|---|---|
| 1. Ingesti (pengambilan data) | Membaca CSV/Excel/JSON, query database, memanggil API | Pandas (`read_csv`, `read_sql`), `requests` |
| 2. Pembersihan (cleaning) | Menangani missing values, duplikat, tipe data yang salah, outlier, format tidak konsisten | Pandas, NumPy |
| 3. Transformasi | Filtering, penggabungan (merge/join), grouping/agregasi, pembuatan fitur baru, normalisasi | Pandas, NumPy |
| 4. Analisis | Statistik deskriptif, korelasi, pengujian hipotesis, pemodelan | NumPy, Pandas, SciPy, scikit-learn |
| 5. Visualisasi | Grafik eksplorasi dan penyajian hasil untuk pengambil keputusan | Matplotlib, Seaborn |
| 6. Pelaporan/penyimpanan | Menyimpan hasil ke CSV/database, laporan PDF/HTML, dashboard | Pandas (`to_csv`, `to_sql`), Matplotlib (`savefig`) |

Contoh konkret analisis data operasional SI, misalnya data transaksi penjualan sebuah toko: (1) data transaksi harian dibaca dari CSV ekspor sistem kasir dengan Pandas; (2) dibersihkan dari baris duplikat, nilai kosong pada kolom jumlah, dan tanggal yang formatnya tidak seragam; (3) ditransformasi dengan menghitung total pendapatan per bulan dan per kategori produk melalui GroupBy, serta menggabungkannya dengan data master produk melalui merge; (4) dianalisis tren dan korelasinya, misalnya hubungan diskon terhadap total penjualan; (5) divisualisasikan menjadi dashboard berisi line plot tren bulanan, bar plot pendapatan per kategori, dan heatmap korelasi; (6) hasilnya disimpan sebagai laporan gambar dan ringkasan teks untuk manajemen. Pipeline seperti ini yang diimplementasikan pada soal praktik 3 dan 6.
