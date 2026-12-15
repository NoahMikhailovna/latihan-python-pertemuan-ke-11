"""
Soal Praktik 5: Analisis time-series data transaksi harian.

Membaca data_transaksi_harian.csv (Tanggal, Jumlah_Transaksi,
Total_Nilai), melakukan resampling ke frekuensi mingguan dan
bulanan, menghitung moving average 7-hari, dan memvisualisasikan
tren dengan line plot beserta confidence interval (pita ±1 std
dari rolling window 7 hari).
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

FOLDER = Path(__file__).resolve().parent
FOLDER_GRAFIK = FOLDER / "grafik"


if __name__ == "__main__":
    print("=== Soal 5: Analisis Time-Series Transaksi Harian ===")
    df = pd.read_csv(FOLDER / "data_transaksi_harian.csv", parse_dates=["Tanggal"])
    df = df.set_index("Tanggal").sort_index()
    print(f"Data harian: {len(df)} hari ({df.index.min().date()} s.d. {df.index.max().date()})")

    mingguan = df.resample("W").sum(numeric_only=True)
    try:
        bulanan = df.resample("ME").sum(numeric_only=True)  # pandas >= 2.2
    except ValueError:
        bulanan = df.resample("M").sum(numeric_only=True)   # pandas lama

    print("\nResampling mingguan (5 minggu pertama):")
    print(mingguan.head().to_string())
    print("\nResampling bulanan:")
    print(bulanan.to_string())

    df["MA_7hari"] = df["Jumlah_Transaksi"].rolling(window=7).mean()
    df["STD_7hari"] = df["Jumlah_Transaksi"].rolling(window=7).std()
    print("\nMoving average 7-hari (7 hari terakhir):")
    print(df[["Jumlah_Transaksi", "MA_7hari"]].tail(7).round(1).to_string())

    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(2, 1, figsize=(13, 9), sharex=False)

    axes[0].plot(df.index, df["Jumlah_Transaksi"], color="lightsteelblue",
                 linewidth=1, label="Transaksi harian")
    axes[0].plot(df.index, df["MA_7hari"], color="navy", linewidth=2,
                 label="Moving average 7-hari")
    axes[0].fill_between(df.index, df["MA_7hari"] - df["STD_7hari"],
                         df["MA_7hari"] + df["STD_7hari"], color="navy",
                         alpha=0.15, label="Confidence interval (±1 std)")
    axes[0].set_title("Tren Jumlah Transaksi Harian + Moving Average 7-Hari")
    axes[0].set_ylabel("Jumlah Transaksi")
    axes[0].legend()

    axes[1].bar(bulanan.index.strftime("%Y-%m"), bulanan["Total_Nilai"], color="seagreen")
    axes[1].set_title("Total Nilai Transaksi per Bulan (Resampling Bulanan)")
    axes[1].set_ylabel("Total Nilai (Rp)")
    axes[1].ticklabel_format(style="plain", axis="y")

    fig.tight_layout()
    FOLDER_GRAFIK.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "svg"):
        fig.savefig(FOLDER_GRAFIK / f"soal5_tren_transaksi.{ext}",
                    dpi=120, bbox_inches="tight")
    plt.close(fig)
    print("\nGrafik disimpan: grafik/soal5_tren_transaksi.png")
