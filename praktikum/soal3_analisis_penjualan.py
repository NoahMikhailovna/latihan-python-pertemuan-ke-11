"""
Soal Praktik 3: Fungsi analisis_data(csv_path).

Membaca CSV data penjualan, membersihkan missing values dan duplikat,
menghitung total pendapatan per bulan dan per kategori produk, lalu
menghasilkan visualisasi dashboard 2x2 (Matplotlib/Seaborn).
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

FOLDER = Path(__file__).resolve().parent
FOLDER_GRAFIK = FOLDER / "grafik"


def analisis_data(csv_path):
    """
    Pipeline analisis data penjualan.

    Returns:
        tuple: (df_bersih, per_bulan: Series, per_kategori: Series)
    """
    df = pd.read_csv(csv_path, parse_dates=["Tanggal"])
    print(f"Data awal: {len(df)} baris, {int(df.isna().sum().sum())} missing values, "
          f"{int(df.duplicated().sum())} baris duplikat")

    # Pembersihan: buang duplikat, isi Total_Pendapatan kosong dari
    # Jumlah x Harga_Satuan, buang baris yang Jumlah-nya kosong
    df = df.drop_duplicates()
    mask = df["Total_Pendapatan"].isna() & df["Jumlah"].notna()
    df.loc[mask, "Total_Pendapatan"] = df.loc[mask, "Jumlah"] * df.loc[mask, "Harga_Satuan"]
    df = df.dropna(subset=["Jumlah", "Total_Pendapatan"]).reset_index(drop=True)
    print(f"Data bersih: {len(df)} baris (missing & duplikat ditangani)")

    df["Bulan"] = df["Tanggal"].dt.to_period("M").astype(str)
    per_bulan = df.groupby("Bulan")["Total_Pendapatan"].sum()
    per_kategori = df.groupby("Kategori")["Total_Pendapatan"].sum().sort_values(ascending=False)

    print("\nTotal pendapatan per bulan:")
    for bulan, total in per_bulan.items():
        print(f"  {bulan}  Rp {total:>14,.0f}".replace(",", "."))
    print("\nTotal pendapatan per kategori:")
    for kategori, total in per_kategori.items():
        print(f"  {kategori:<14} Rp {total:>14,.0f}".replace(",", "."))
    print(f"\nTotal keseluruhan: Rp {df['Total_Pendapatan'].sum():,.0f}".replace(",", "."))

    # Dashboard 2x2
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    fig.suptitle("Dashboard Analisis Penjualan", fontsize=15, fontweight="bold")

    per_bulan.plot(kind="bar", ax=axes[0, 0], color="steelblue")
    axes[0, 0].set_title("Total Pendapatan per Bulan")
    axes[0, 0].set_ylabel("Pendapatan (Rp)")
    axes[0, 0].tick_params(axis="x", rotation=30)

    per_kategori.plot(kind="bar", ax=axes[0, 1], color="seagreen")
    axes[0, 1].set_title("Total Pendapatan per Kategori")
    axes[0, 1].set_ylabel("Pendapatan (Rp)")
    axes[0, 1].tick_params(axis="x", rotation=20)

    sns.boxplot(data=df, x="Kategori", y="Total_Pendapatan", ax=axes[1, 0])
    axes[1, 0].set_title("Distribusi Nilai Transaksi per Kategori")
    axes[1, 0].tick_params(axis="x", rotation=20)

    per_bulan.plot(kind="line", marker="o", ax=axes[1, 1], color="darkorange")
    axes[1, 1].set_title("Tren Pendapatan Bulanan")
    axes[1, 1].set_ylabel("Pendapatan (Rp)")
    axes[1, 1].tick_params(axis="x", rotation=30)

    fig.tight_layout()
    FOLDER_GRAFIK.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "svg"):
        fig.savefig(FOLDER_GRAFIK / f"soal3_dashboard_penjualan.{ext}",
                    dpi=120, bbox_inches="tight")
    plt.close(fig)
    print("Dashboard disimpan: grafik/soal3_dashboard_penjualan.png")
    return df, per_bulan, per_kategori


if __name__ == "__main__":
    print("=== Soal 3: analisis_data() — Data Penjualan ===")
    analisis_data(FOLDER / "data_penjualan.csv")
