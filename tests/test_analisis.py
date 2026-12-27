
import pandas as pd
from modules.analisis import ringkas_penjualan


def test_ringkas_normal():
    df = pd.DataFrame(
        {
            "kategori": ["Elektronik", "Elektronik", "Aksesoris"],
            "jumlah": [2, 1, 5],
            "harga": [1000000, 1000000, 50000],
        }
    )
    hasil = ringkas_penjualan(df)
    total_el = hasil.loc[hasil["kategori"] == "Elektronik", "total"].values[0]
    assert total_el == 3000000


def test_ringkas_data_kosong():
    df = pd.DataFrame(columns=["kategori", "jumlah", "harga"])
    hasil = ringkas_penjualan(df)
    assert hasil.empty


def test_ringkas_ada_missing_value():
    df = pd.DataFrame(
        {
            "kategori": ["Aksesoris", "Aksesoris"],
            "jumlah": [2, None],
            "harga": [50000, 50000],
        }
    )
    hasil = ringkas_penjualan(df)
    assert hasil["total"].values[0] == 100000


def test_ringkas_ada_duplikat():
    df = pd.DataFrame(
        {
            "kategori": ["Elektronik", "Elektronik"],
            "jumlah": [1, 1],
            "harga": [500000, 500000],
        }
    )
    hasil = ringkas_penjualan(df)
    assert hasil["total"].values[0] == 500000