"""
Soal Praktik 4: Merge data mahasiswa + nilai, hitung IPK.

Menggabungkan data_mahasiswa.csv (NIM, Nama, Prodi) dengan
data_nilai.csv (NIM, Kode_MK, Nilai) memakai pd.merge(), menghitung
IPK per mahasiswa (bobot tiap mata kuliah sama), mengidentifikasi
top-10 mahasiswa, dan memvisualisasikan distribusi IPK per prodi
dengan Seaborn.

Konversi nilai 0-100 ke bobot 4.0: A (>=85)=4, B (>=70)=3,
C (>=55)=2, D (>=40)=1, E (<40)=0. IPK = rata-rata bobot.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

FOLDER = Path(__file__).resolve().parent
FOLDER_GRAFIK = FOLDER / "grafik"


def nilai_ke_bobot(nilai):
    return np.select(
        [nilai >= 85, nilai >= 70, nilai >= 55, nilai >= 40],
        [4.0, 3.0, 2.0, 1.0],
        default=0.0,
    )


if __name__ == "__main__":
    print("=== Soal 4: Merge Mahasiswa + Nilai, Hitung IPK ===")
    mahasiswa = pd.read_csv(FOLDER / "data_mahasiswa.csv", dtype={"NIM": str})
    nilai = pd.read_csv(FOLDER / "data_nilai.csv", dtype={"NIM": str})
    print(f"Data mahasiswa: {len(mahasiswa)} baris, data nilai: {len(nilai)} baris")

    gabungan = pd.merge(mahasiswa, nilai, on="NIM", how="inner")
    gabungan["Bobot"] = nilai_ke_bobot(gabungan["Nilai"])
    print(f"Hasil merge (inner join NIM): {len(gabungan)} baris")

    ipk = (gabungan.groupby(["NIM", "Nama", "Prodi"], as_index=False)
           .agg(IPK=("Bobot", "mean"), Rata_Rata_Nilai=("Nilai", "mean"),
                Jumlah_MK=("Kode_MK", "count"))
           .sort_values("IPK", ascending=False)
           .reset_index(drop=True))
    ipk["IPK"] = ipk["IPK"].round(2)
    ipk["Rata_Rata_Nilai"] = ipk["Rata_Rata_Nilai"].round(1)

    print("\nTop-10 mahasiswa berdasarkan IPK:")
    print(ipk.head(10).to_string(index=False))

    print("\nRata-rata IPK per prodi:")
    print(ipk.groupby("Prodi")["IPK"].agg(["count", "mean", "min", "max"])
          .round(2).to_string())

    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    sns.boxplot(data=ipk, x="Prodi", y="IPK", ax=axes[0])
    axes[0].set_title("Distribusi IPK per Prodi (Box Plot)")
    sns.violinplot(data=ipk, x="Prodi", y="IPK", inner="quartile", ax=axes[1])
    axes[1].set_title("Distribusi IPK per Prodi (Violin Plot)")
    fig.tight_layout()
    FOLDER_GRAFIK.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "svg"):
        fig.savefig(FOLDER_GRAFIK / f"soal4_distribusi_ipk_per_prodi.{ext}",
                    dpi=120, bbox_inches="tight")
    plt.close(fig)
    print("\nGrafik disimpan: grafik/soal4_distribusi_ipk_per_prodi.png")
