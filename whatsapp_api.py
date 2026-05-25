from flask import Flask, request, jsonify
import requests
from threading import Thread

# =====================================
# TOKEN FONNTE
# =====================================
TOKEN = "jFFc3VUSDEB7GHwiQqUf"

# =====================================
# FLASK
# =====================================
app_flask = Flask(__name__)

# =====================================
# WEBHOOK WHATSAPP
# =====================================
@app_flask.route("/webhook", methods=["POST"])
def webhook():
    payload = request.get_json(silent=True) or {}

    # Ambil pesan masuk dari JSON atau form-data
    pesan = (
        payload.get("message")
        or payload.get("text")
        or request.form.get("message")
        or request.values.get("message")
        or ""
    )

    # Ambil nomor pengirim dari JSON atau form-data
    nomor = (
        payload.get("sender")
        or payload.get("from")
        or payload.get("phone")
        or request.form.get("sender")
        or request.values.get("sender")
    )

    if not nomor or not pesan:
        app_flask.logger.warning("Webhook diterima tanpa nomor atau pesan: %s", payload or request.form)
        return jsonify({"error": "missing sender or message"}), 400

    pesan = pesan.lower()

    # =====================================
    # AUTO JAWAB
    # =====================================
    jawaban = "❌ Maaf pertanyaan belum tersedia."

    if "biaya" in pesan:

        jawaban = """
🎓 BIAYA KULIAH

Semester 1 : Rp 5.300.000
Semester 2-8 : Rp 2.950.000

SPP dapat dicicil 4x.
"""

    elif "beasiswa" in pesan:

        jawaban = """
🎓 BEASISWA

1. KIP-K
2. Prestasi
3. Roadshow
"""

    elif "jadwal" in pesan:

        jawaban = """
🎓 JADWAL PENDAFTARAN

Gelombang 1:
Januari - April 2026

Gelombang 2:
April - September 2026
"""

    elif "alamat" in pesan:

        jawaban = """
🎓 ALAMAT KAMPUS

UPGRISBA Padang
Jl. Gunung Pangilun
"""

    elif "prodi" in pesan:

        jawaban = """
🎓 PROGRAM STUDI

S1 SAINS DATA
"""

    elif "halo" in pesan:

        jawaban = """
👋 Halo calon mahasiswa UPGRISBA

Silakan tanyakan:
- biaya
- beasiswa
- jadwal
- alamat
- prodi
"""

    # =====================================
    # KIRIM BALASAN
    # =====================================
    try:
        response = requests.post(
            "https://api.fonnte.com/send",
            headers={"Authorization": TOKEN},
            json={"target": nomor, "message": jawaban},
            timeout=10,
        )
        response.raise_for_status()
    except requests.RequestException as exc:
        app_flask.logger.error("Gagal mengirim balasan WA: %s", exc)
        return jsonify({"error": "failed to send message", "details": str(exc)}), 500

    app_flask.logger.info("Balasan dikirim ke %s", nomor)
    return jsonify({"status": "ok"}), 200

# =====================================
# JALANKAN FLASK
# =====================================
def run_flask():
    app_flask.run(host="0.0.0.0", port=5000)

Thread(target=run_flask, daemon=True).start()

if __name__ == "__main__":
    run_flask()