from flask import Flask, jsonify, request
from modules.db import (
    init_db,
    tambah_penjualan,
    ambil_semua_penjualan,
    ambil_dataframe,
)
from modules.analisis import ringkas_penjualan
from modules.visualisasi import buat_grafik

app = Flask(__name__)
init_db()


@app.route("/penjualan", methods=["GET", "POST"])
def kelola_penjualan():
    if request.method == "POST":
        data = request.get_json()
        if not data or "kategori" not in data:
            return jsonify({"error": "Data tidak lengkap"}), 400
        tambah_penjualan(data["kategori"], data["jumlah"], data["harga"])
        return jsonify({"pesan": "Data berhasil ditambahkan"}), 201
    return jsonify(ambil_semua_penjualan())


@app.route("/ringkasan", methods=["GET"])
def ringkasan():
    df = ambil_dataframe()
    hasil = ringkas_penjualan(df)
    return jsonify(hasil.to_dict(orient="records"))


@app.route("/grafik-tren", methods=["GET"])
def grafik():
    df = ambil_dataframe()
    hasil = ringkas_penjualan(df)
    if hasil.empty:
        return jsonify({"error": "Belum ada data untuk grafik"}), 404
    path = buat_grafik(hasil)
    return jsonify({"pesan": "Grafik berhasil dibuat", "file": path})


if __name__ == "__main__":
    app.run(debug=True)