import pandas as pd
import pytest

from modules.analisis import ringkas_penjualan


def test_ringkas_penjualan_normal():
    """Menguji perhitungan total per kategori pada data normal."""
    df = pd.DataFrame({
        'kategori': ['Elektronik', 'Elektronik', 'Aksesoris'],
        'jumlah': [2, 1, 5],
        'harga': [1000000, 1000000, 50000],
    })
    hasil = ringkas_penjualan(df)
    total_elektronik = hasil.loc[
        hasil['kategori'] == 'Elektronik', 'total'
    ].values[0]
    total_aksesoris = hasil.loc[
        hasil['kategori'] == 'Aksesoris', 'total'
    ].values[0]

    assert total_elektronik == 3000000
    assert total_aksesoris == 250000


def test_ringkas_penjualan_missing_dan_duplikat():
    """Menguji pembersihan nilai kosong (NaN) dan baris duplikat."""
    df = pd.DataFrame({
        'kategori': [
            'Elektronik',
            'Elektronik',
            'Aksesoris',
            'Aksesoris',
            'Aksesoris',
        ],
        'jumlah': [2, 2, None, 3, 4],
        'harga': [1000000, 1000000, 50000, None, 25000],
    })
    hasil = ringkas_penjualan(df)
    total_elektronik = hasil.loc[
        hasil['kategori'] == 'Elektronik', 'total'
    ].values[0]
    total_aksesoris = hasil.loc[
        hasil['kategori'] == 'Aksesoris', 'total'
    ].values[0]

    assert total_elektronik == 2000000
    assert total_aksesoris == 100000


def test_ringkas_penjualan_dataframe_kosong():
    """Kasus batas: DataFrame kosong mengembalikan hasil kosong."""
    df = pd.DataFrame(columns=['kategori', 'jumlah', 'harga'])
    hasil = ringkas_penjualan(df)

    assert hasil.empty
    assert list(hasil.columns) == ['kategori', 'total']


def test_ringkas_penjualan_kolom_tidak_lengkap():
    """Kasus galat: kolom wajib hilang memicu KeyError."""
    df = pd.DataFrame({
        'kategori': ['Aksesoris'],
        'jumlah': [2],
    })
    with pytest.raises(KeyError):
        ringkas_penjualan(df)

        