# Sistem Analisis Penjualan Toko
Aplikasi untuk mencatat, membersihkan, menganalisis, dan memvisualisasikan data penjualan toko.

## Anggota Kelompok
- Nama 1 (NIM) - Backend & Database (`db.py`, `app.py`)
- Nama 2 (NIM) - Analisis Data (`analisis.py`)
- Nama 3 (NIM) - Visualisasi & Testing (`visualisasi.py`, `test_analisis.py`)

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