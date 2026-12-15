# Latihan Python Pertemuan ke-11

**Topik:** Pengolahan dan Visualisasi Data Menggunakan NumPy, Pandas, Matplotlib/Seaborn

- **Nama:** Fakhry Ahmad Fauzan
- **NPM:** 20241320038

## Isi Repository

### 1. Teori — folder `teori/`
- `Jawaban_Teori.md` — jawaban tertulis 10 soal teori (list vs NumPy array, broadcasting, .loc vs .iloc, split-apply-combine GroupBy, tipe join pd.merge, strategi missing values, Matplotlib vs Seaborn, box plot vs violin plot, heatmap korelasi, pipeline pengolahan data).

### 2. Praktikum — folder `praktikum/`
| Soal | File | Keterangan |
|---|---|---|
| 1 | `soal1_simulasi_nilai_ujian.py` | Simulasi 10.000 nilai ujian distribusi normal (NumPy), persentase grade A-D, histogram Matplotlib |
| 2 | `soal2_analisis_karyawan.py` | DataFrame 50 karyawan, rata-rata gaji per departemen, gaji tertinggi, masa kerja, bar plot + box plot Seaborn |
| 3 | `soal3_analisis_penjualan.py` | Fungsi `analisis_data(csv_path)`: bersihkan missing values & duplikat `data_penjualan.csv`, total per bulan & kategori, dashboard 2x2 |
| 4 | `soal4_merge_ipk_mahasiswa.py` | Merge `data_mahasiswa.csv` + `data_nilai.csv`, IPK per mahasiswa, top-10, distribusi IPK per prodi (Seaborn) |
| 5 | `soal5_analisis_time_series.py` | Time-series `data_transaksi_harian.csv`: resampling mingguan/bulanan, moving average 7-hari, line plot + confidence interval |
| 6 | `soal6_generate_report.py` | Fungsi `generate_report(data_path, output_dir)`: pipeline lengkap, heatmap korelasi, pairplot, bar agregasi, summary text di `laporan/` |

Grafik hasil visualisasi tersimpan di `praktikum/grafik/` (dan `praktikum/laporan/` untuk soal 6).

### 3. Screenshot Hasil Praktikum — folder `screenshot_hasil_praktikum/`
Screenshot output saat kode praktikum dijalankan, satu file per soal praktikum (soal 1-6).

## Cara Menjalankan

```bash
pip install -r requirements.txt
python praktikum/soal1_simulasi_nilai_ujian.py
python praktikum/soal2_analisis_karyawan.py
python praktikum/soal3_analisis_penjualan.py
python praktikum/soal4_merge_ipk_mahasiswa.py
python praktikum/soal5_analisis_time_series.py
python praktikum/soal6_generate_report.py
```
