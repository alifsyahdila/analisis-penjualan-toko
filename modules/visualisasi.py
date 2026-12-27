import matplotlib.pyplot as plt


def buat_grafik(df_ringkasan, output_path="data/grafik_penjualan.png"):
    """Membuat grafik batang total penjualan per kategori."""
    plt.figure(figsize=(8, 5))
    plt.bar(df_ringkasan["kategori"], df_ringkasan["total"], color="skyblue")
    plt.title("Total Penjualan per Kategori")
    plt.xlabel("Kategori")
    plt.ylabel("Total (Rp)")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    return output_path