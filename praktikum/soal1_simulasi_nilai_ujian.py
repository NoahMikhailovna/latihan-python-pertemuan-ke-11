"""
Soal Praktik 1: Simulasi 10.000 nilai ujian dengan NumPy.

Nilai disimulasikan dari distribusi normal (mean=75, std=10),
dihitung persentase grade A (>85), B (70-85), C (55-70), D (<55),
dan distribusinya divisualisasikan dengan histogram Matplotlib.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # backend non-interaktif: simpan ke file
import matplotlib.pyplot as plt
import numpy as np

FOLDER = Path(__file__).resolve().parent
FOLDER_GRAFIK = FOLDER / "grafik"


def simpan_grafik(fig, nama):
    FOLDER_GRAFIK.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "svg"):
        fig.savefig(FOLDER_GRAFIK / f"{nama}.{ext}", dpi=120, bbox_inches="tight")
    plt.close(fig)
    return FOLDER_GRAFIK / f"{nama}.png"


if __name__ == "__main__":
    print("=== Soal 1: Simulasi Nilai Ujian (NumPy) ===")

    rng = np.random.default_rng(seed=42)  # seed tetap: hasil dapat direproduksi
    nilai = rng.normal(loc=75, scale=10, size=10_000)
    nilai = np.clip(nilai, 0, 100)  # nilai ujian dibatasi rentang 0-100

    print(f"Jumlah mahasiswa : {len(nilai):,}".replace(",", "."))
    print(f"Rata-rata        : {nilai.mean():.2f}")
    print(f"Standar deviasi  : {nilai.std():.2f}")
    print(f"Median           : {np.median(nilai):.2f}")
    print(f"Minimum-Maksimum : {nilai.min():.1f} - {nilai.max():.1f}")

    grade = {
        "A (>85)": nilai > 85,
        "B (70-85)": (nilai > 70) & (nilai <= 85),
        "C (55-70)": (nilai > 55) & (nilai <= 70),
        "D (<55)": nilai <= 55,
    }
    print("\nDistribusi grade:")
    for label, mask in grade.items():
        jumlah = int(mask.sum())
        print(f"  {label:<10} {jumlah:>6,} mahasiswa ({jumlah / len(nilai) * 100:5.2f}%)".replace(",", "."))

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(nilai, bins=40, color="steelblue", edgecolor="white", linewidth=0.4)
    ax.axvline(nilai.mean(), color="red", linestyle="--", label=f"Rata-rata = {nilai.mean():.1f}")
    for batas in (55, 70, 85):
        ax.axvline(batas, color="gray", linestyle=":", linewidth=1)
    ax.set_title("Distribusi 10.000 Nilai Ujian (Normal: mean=75, std=10)")
    ax.set_xlabel("Nilai")
    ax.set_ylabel("Jumlah Mahasiswa")
    ax.legend()
    path = simpan_grafik(fig, "soal1_histogram_nilai_ujian")
    print(f"\nHistogram disimpan: grafik/{path.name}")
