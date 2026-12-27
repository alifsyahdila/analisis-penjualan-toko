# Sistem Analisis Penjualan Toko
Aplikasi untuk mencatat, membersihkan, menganalisis, dan memvisualisasikan data penjualan toko.

## Anggota Kelompok
- Bisma Wisesa (202455103) - Backend & Database (`db.py`, `app.py`)
- Adzani Irgi (202455101) - Analisis Data (`analisis.py`)
- Azka Azkya Nur Hidayat 67 (202455102) - Visualisasi & API (`visualisasi.py`, `test_analisis.py`)
- M Alif Syahdila Rivian (1202455108) - Pengujian & Dokumentasi

## Cara Menjalankan
1. `python -m venv venv`
2. `venv\Scripts\activate` (Windows) atau `source venv/bin/activate` (Mac/Linux)
3. `pip install -r requirements.txt`
4. `python app.py`

## Endpoint API
- `GET /penjualan` : Menampilkan semua data penjualan
- `POST /penjualan` : Menambah data penjualan
- `GET /ringkasan` : Menampilkan ringkasan total penjualan per kategori
- `GET /grafik-tren` : Menghasilkan grafik penjualan