import pandas as pd


def ringkas_penjualan(df):
    """Membersihkan data dan meringkas total penjualan per kategori."""
    if df.empty:
        return pd.DataFrame(columns=["kategori", "total"])
    df = df.dropna(subset=["jumlah", "harga"]).drop_duplicates()
    df["total"] = df["jumlah"] * df["harga"]
    return df.groupby("kategori", as_index=False)["total"].sum()