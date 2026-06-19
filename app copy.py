"""
Chatbot AI sederhana berbasis web menggunakan Flask + Google Gemini API (AI Studio).

Cara menjalankan:
1. Install dependencies:  pip install -r requirements.txt
2. Set API key Google AI Studio kamu di environment variable GOOGLE_API_KEY
   - Linux/Mac: export GOOGLE_API_KEY="AIzaxxxxxxxx"
   - Windows (PowerShell): $env:GOOGLE_API_KEY="AIzaxxxxxxxx"
3. Jalankan: python app.py
4. Buka browser ke http://127.0.0.1:5000
"""

import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# Ambil API key dari environment variable (JANGAN hardcode key di sini)
API_KEY = os.environ.get("GOOGLE_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")
else:
    model = None

# Menyimpan riwayat percakapan sederhana di memori (per-server, bukan per-user)
# Untuk aplikasi nyata dengan banyak pengguna, gunakan session/database.
conversation_history = []

SYSTEM_PROMPT = "Kamu adalah asisten AI yang ramah, menjawab dalam Bahasa Indonesia, jelas dan singkat."


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    if model is None:
        return jsonify({
            "error": "API key belum diatur. Set environment variable GOOGLE_API_KEY terlebih dahulu."
        }), 400

    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "Pesan tidak boleh kosong."}), 400

    conversation_history.append({"role": "user", "parts": [user_message]})

    try:
        # Gemini menggunakan format chat history dengan role "user" dan "model"
        chat_session = model.start_chat(history=conversation_history[:-1])
        response = chat_session.send_message(
            f"{SYSTEM_PROMPT}\n\nPesan pengguna: {user_message}"
            if len(conversation_history) == 1
            else user_message
        )
        reply_text = response.text

        conversation_history.append({"role": "model", "parts": [reply_text]})

        return jsonify({"reply": reply_text})

    except Exception as e:
        return jsonify({"error": f"Terjadi kesalahan: {str(e)}"}), 500


@app.route("/api/reset", methods=["POST"])
def reset():
    conversation_history.clear()
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)