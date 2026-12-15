"""
Soal Praktik 6: Fungsi generate_report(data_path, output_dir).

Pipeline data lengkap: baca data, bersihkan (missing values,
duplikat, tipe data), analisis (deskriptif, korelasi, grouping),
lalu hasilkan laporan visual (heatmap korelasi, pairplot, bar plot
agregasi) yang disimpan ke output_dir. Menangani error dan
menghasilkan summary text (summary.txt).
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

FOLDER = Path(__file__).resolve().parent


def generate_report(data_path, output_dir):
    """
    Menjalankan pipeline laporan lengkap.

    Returns:
        dict: ringkasan hasil, atau None bila terjadi error.
    """
    data_path, output_dir = Path(data_path), Path(output_dir)
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: file {data_path.name} tidak ditemukan.")
        return None
    except pd.errors.ParserError as e:
        print(f"Error: file {data_path.name} tidak dapat dibaca sebagai CSV ({e}).")
        return None

    output_dir.mkdir(parents=True, exist_ok=True)
    baris_awal = len(df)
    missing_awal = int(df.isna().sum().sum())
    duplikat_awal = int(df.duplicated().sum())

    # --- Pembersihan: duplikat, tipe data, missing values ---
    df = df.drop_duplicates()
    if "Tanggal" in df.columns:
        df["Tanggal"] = pd.to_datetime(df["Tanggal"], errors="coerce")
    kolom_numerik = df.select_dtypes(include="number").columns.tolist()
    for kolom in kolom_numerik:  # imputasi median untuk kolom numerik
        df[kolom] = df[kolom].fillna(df[kolom].median())
    df = df.dropna().reset_index(drop=True)

    # --- Analisis: deskriptif, korelasi, grouping ---
    deskriptif = df[kolom_numerik].describe().round(2)
    korelasi = df[kolom_numerik].corr().round(2)
    kolom_grup = "Kategori" if "Kategori" in df.columns else None
    agregasi = (df.groupby(kolom_grup)[kolom_numerik[-1]].sum()
                .sort_values(ascending=False) if kolom_grup else None)

    # --- Laporan visual ---
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(korelasi, annot=True, cmap="coolwarm", vmin=-1, vmax=1, ax=ax)
    ax.set_title("Heatmap Korelasi Antarvariabel Numerik")
    fig.tight_layout()
    for ext in ("png", "svg"):
        fig.savefig(output_dir / f"heatmap_korelasi.{ext}", dpi=120, bbox_inches="tight")
    plt.close(fig)

    pair = sns.pairplot(df, vars=kolom_numerik, hue=kolom_grup,
                        plot_kws={"rasterized": True}, height=2.2)
    pair.figure.suptitle("Pairplot Variabel Numerik", y=1.02)
    for ext in ("png", "svg"):
        pair.figure.savefig(output_dir / f"pairplot.{ext}", dpi=120, bbox_inches="tight")
    plt.close(pair.figure)

    if agregasi is not None:
        fig, ax = plt.subplots(figsize=(9, 5))
        agregasi.plot(kind="bar", ax=ax, color="steelblue")
        ax.set_title(f"Total {kolom_numerik[-1]} per {kolom_grup}")
        ax.set_ylabel(kolom_numerik[-1])
        ax.tick_params(axis="x", rotation=20)
        fig.tight_layout()
        for ext in ("png", "svg"):
            fig.savefig(output_dir / f"bar_agregasi.{ext}", dpi=120, bbox_inches="tight")
        plt.close(fig)

    # --- Summary text ---
    baris = [
        "LAPORAN ANALISIS DATA",
        f"Sumber data      : {data_path.name}",
        f"Baris awal       : {baris_awal}",
        f"Missing values   : {missing_awal} (diimputasi median / dibuang)",
        f"Baris duplikat   : {duplikat_awal} (dibuang)",
        f"Baris bersih     : {len(df)}",
        "",
        "Statistik deskriptif:",
        deskriptif.to_string(),
        "",
        "Matriks korelasi:",
        korelasi.to_string(),
    ]
    if agregasi is not None:
        baris += ["", f"Total {kolom_numerik[-1]} per {kolom_grup}:",
                  agregasi.to_string()]
    baris += ["", "File laporan visual: heatmap_korelasi.png, pairplot.png, bar_agregasi.png"]
    summary = "\n".join(baris)
    (output_dir / "summary.txt").write_text(summary, encoding="utf-8")

    print(summary)
    print(f"\nLaporan tersimpan di folder: {output_dir.name}/")
    return {"baris_awal": baris_awal, "baris_bersih": len(df),
            "missing": missing_awal, "duplikat": duplikat_awal}


if __name__ == "__main__":
    print("=== Soal 6: generate_report() — Pipeline Laporan Lengkap ===")
    hasil = generate_report(FOLDER / "data_penjualan.csv", FOLDER / "laporan")

    print("\n--- Demo error handling ---")
    generate_report(FOLDER / "data_tidak_ada.csv", FOLDER / "laporan")
