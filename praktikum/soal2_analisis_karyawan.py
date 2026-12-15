"""
Soal Praktik 2: Analisis data 50 karyawan dengan Pandas + Seaborn.

DataFrame karyawan (NIP, Nama, Departemen, Gaji, Tahun_Masuk) dibuat
dengan data simulasi ber-seed tetap. Analisis: rata-rata gaji per
departemen, karyawan bergaji tertinggi, distribusi masa kerja.
Visualisasi: bar plot dan box plot Seaborn.
"""

from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

FOLDER = Path(__file__).resolve().parent
FOLDER_GRAFIK = FOLDER / "grafik"


def simpan_grafik(fig, nama):
    FOLDER_GRAFIK.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "svg"):
        fig.savefig(FOLDER_GRAFIK / f"{nama}.{ext}", dpi=120, bbox_inches="tight")
    plt.close(fig)
    return FOLDER_GRAFIK / f"{nama}.png"


def buat_data_karyawan(jumlah=50):
    rng = np.random.default_rng(seed=7)
    departemen = ["IT", "Keuangan", "SDM", "Operasional", "Pemasaran"]
    gaji_dasar = {"IT": 12_000_000, "Keuangan": 10_500_000, "SDM": 9_000_000,
                  "Operasional": 8_500_000, "Pemasaran": 9_500_000}
    nama_depan = ["Andi", "Budi", "Citra", "Dewi", "Eko", "Fitri", "Gilang", "Hana",
                  "Irfan", "Joko", "Kartika", "Lukman", "Maya", "Nanda", "Oki",
                  "Putri", "Rian", "Sari", "Teguh", "Umi"]
    nama_belakang = ["Pratama", "Santoso", "Lestari", "Anggraini", "Prasetyo",
                     "Rahmawati", "Ramadhan", "Kusuma", "Hakim", "Susilo"]
    dept = rng.choice(departemen, size=jumlah)
    return pd.DataFrame({
        "NIP": [f"19{85 + i % 15}0101{i:04d}" for i in range(jumlah)],
        "Nama": [f"{rng.choice(nama_depan)} {rng.choice(nama_belakang)}" for _ in range(jumlah)],
        "Departemen": dept,
        "Gaji": [int(rng.normal(gaji_dasar[d], 1_800_000) // 1000 * 1000) for d in dept],
        "Tahun_Masuk": rng.integers(2010, 2026, size=jumlah),
    })


if __name__ == "__main__":
    print("=== Soal 2: Analisis 50 Karyawan (Pandas + Seaborn) ===")
    df = buat_data_karyawan()
    tahun_ini = date.today().year
    df["Masa_Kerja"] = tahun_ini - df["Tahun_Masuk"]

    print("\nRata-rata gaji per departemen:")
    rata_rata = df.groupby("Departemen")["Gaji"].agg(["count", "mean"]).sort_values("mean", ascending=False)
    for dept, baris in rata_rata.iterrows():
        print(f"  {dept:<13} {int(baris['count']):>2} karyawan  Rp {baris['mean']:>12,.0f}".replace(",", "."))

    tertinggi = df.loc[df["Gaji"].idxmax()]
    gaji_tertinggi = f"Rp {tertinggi['Gaji']:,.0f}".replace(",", ".")
    print(f"\nGaji tertinggi: {tertinggi['Nama']} ({tertinggi['Departemen']}), "
          f"{gaji_tertinggi}, masuk {int(tertinggi['Tahun_Masuk'])}")

    print(f"\nDistribusi masa kerja (per {tahun_ini}):")
    print(f"  Rata-rata : {df['Masa_Kerja'].mean():.1f} tahun")
    print(f"  Median    : {df['Masa_Kerja'].median():.0f} tahun")
    print(f"  Terlama   : {df['Masa_Kerja'].max()} tahun, Terbaru: {df['Masa_Kerja'].min()} tahun")
    print(df.groupby("Departemen")["Masa_Kerja"].mean().round(1)
          .rename("Rata-rata masa kerja (tahun)").to_string())

    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(data=df, x="Departemen", y="Gaji", estimator="mean", errorbar=None, ax=ax)
    ax.set_title("Rata-rata Gaji per Departemen")
    ax.set_ylabel("Rata-rata Gaji (Rp)")
    ax.ticklabel_format(style="plain", axis="y")
    path1 = simpan_grafik(fig, "soal2_bar_rata_rata_gaji")

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.boxplot(data=df, x="Departemen", y="Gaji", ax=ax)
    ax.set_title("Distribusi Gaji per Departemen (Box Plot)")
    ax.set_ylabel("Gaji (Rp)")
    ax.ticklabel_format(style="plain", axis="y")
    path2 = simpan_grafik(fig, "soal2_boxplot_gaji")

    print(f"\nGrafik disimpan: grafik/{path1.name}, grafik/{path2.name}")
