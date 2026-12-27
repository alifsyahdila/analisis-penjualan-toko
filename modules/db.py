import sqlite3
import pandas as pd

DB_PATH = "data/penjualan.db"


def koneksi_db():
    return sqlite3.connect(DB_PATH)


def init_db():
    with koneksi_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS penjualan (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kategori TEXT NOT NULL,
                jumlah INTEGER NOT NULL,
                harga REAL NOT NULL
            )
            """
        )


def tambah_penjualan(kategori, jumlah, harga):
    with koneksi_db() as conn:
        conn.execute(
            "INSERT INTO penjualan (kategori, jumlah, harga) VALUES (?, ?, ?)",
            (kategori, jumlah, harga),
        )


def ambil_semua_penjualan():
    with koneksi_db() as conn:
        cursor = conn.execute("SELECT id, kategori, jumlah, harga FROM penjualan")
        rows = cursor.fetchall()
    return [
        {"id": r[0], "kategori": r[1], "jumlah": r[2], "harga": r[3]}
        for r in rows
    ]


def ambil_dataframe():
    with koneksi_db() as conn:
        return pd.read_sql_query("SELECT * FROM penjualan", conn)


def ubah_penjualan(id_item, jumlah, harga):
    with koneksi_db() as conn:
        conn.execute(
            "UPDATE penjualan SET jumlah = ?, harga = ? WHERE id = ?",
            (jumlah, harga, id_item),
        )


def hapus_penjualan(id_item):
    with koneksi_db() as conn:
        conn.execute("DELETE FROM penjualan WHERE id = ?", (id_item,))