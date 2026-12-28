import io
from matplotlib.figure import Figure


def buat_grafik_kategori(ringkasan_df, simpan_path=None):
    """Membuat grafik batang total penjualan per kategori.

    Jika simpan_path diisi, grafik juga disimpan ke berkas PNG.
    Mengembalikan BytesIO berisi gambar PNG untuk endpoint Flask.
    """
    if ringkasan_df.empty:
        raise ValueError("Data ringkasan kosong, grafik tidak bisa dibuat.")

    fig = Figure(figsize=(8, 5))
    ax = fig.add_subplot(111)

    kategori = ringkasan_df['kategori']
    total = ringkasan_df['total']

    bars = ax.bar(kategori, total, color='#2b6cb0')
    ax.set_title('Total Penjualan per Kategori', fontsize=14, pad=12)
    ax.set_xlabel('Kategori Produk')
    ax.set_ylabel('Total Penjualan (Rp)')
    ax.grid(axis='y', linestyle='--', alpha=0.6)
    ax.bar_label(bars, fmt='{:,.0f}', padding=3)
    ax.ticklabel_format(style='plain', axis='y')

    fig.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format='png', dpi=120)
    if simpan_path:
        fig.savefig(simpan_path, format='png', dpi=120)

    buffer.seek(0)
    return buffer


def buat_grafik_jumlah_unit(df, simpan_path=None):
    """Membuat grafik batang total unit terjual per kategori."""
    if df.empty:
        raise ValueError("Data penjualan kosong, grafik tidak bisa dibuat.")

    data = df.dropna(subset=['kategori', 'jumlah']).drop_duplicates()
    ringkasan = data.groupby('kategori')['jumlah'].sum().reset_index()

    if ringkasan.empty:
        raise ValueError("Tidak ada data valid untuk grafik jumlah unit.")

    fig = Figure(figsize=(8, 5))
    ax = fig.add_subplot(111)

    bars = ax.bar(ringkasan['kategori'], ringkasan['jumlah'], color='#2f855a')
    ax.set_title('Total Unit Terjual per Kategori', fontsize=14, pad=12)
    ax.set_xlabel('Kategori Produk')
    ax.set_ylabel('Jumlah Unit Terjual')
    ax.grid(axis='y', linestyle='--', alpha=0.6)
    ax.bar_label(bars, fmt='{:,.0f}', padding=3)

    fig.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format='png', dpi=120)
    if simpan_path:
        fig.savefig(simpan_path, format='png', dpi=120)

    buffer.seek(0)
    return buffer
