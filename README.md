# Chatbot AI berbasis Web (Python + Flask + Google Gemini API)

Chatbot tanya-jawab sederhana yang bisa dijalankan di browser, menggunakan Flask sebagai server dan Google Gemini API (dari Google AI Studio) sebagai "otak" AI-nya.

## Struktur Folder

```
chatbot-ai/
├── app.py              # Backend Flask
├── requirements.txt    # Daftar dependency Python
├── templates/
│   └── index.html      # Halaman chat
└── static/
    ├── style.css        # Tampilan
    └── script.js         # Logika chat di browser
```

## Cara Menjalankan

### 1. Install Python
Pastikan Python 3.9+ sudah terinstall. Cek dengan:
```
python --version
```

### 2. Install dependency
Masuk ke folder `chatbot-ai`, lalu jalankan:
```
pip install -r requirements.txt
```

### 3. Dapatkan API Key dari Google AI Studio
- Buka https://aistudio.google.com/app/apikey
- Login dengan akun Google
- Klik **Create API Key**
- Copy key yang muncul (formatnya `AIzaSy...`)

> Google AI Studio memberikan kuota gratis yang cukup besar untuk pemakaian pribadi/belajar.

### 4. Simpan API Key sebagai environment variable

Ini penting — supaya key tidak ditulis langsung di kode.

**Windows (PowerShell):**
```
$env:GOOGLE_API_KEY="AIzaSyxxxxxxxxxxxxx"
```

**Mac/Linux (Terminal):**
```
export GOOGLE_API_KEY="AIzaSyxxxxxxxxxxxxx"
```

Ganti `AIzaSyxxxxxxxxxxxxx` dengan key asli kamu. Perintah ini harus dijalankan di terminal yang sama dengan yang akan kamu pakai menjalankan `app.py`.

### 5. Jalankan server
```
python app.py
```

### 6. Buka di browser
```
http://127.0.0.1:5000
```

## Cara Kerja Singkat
- `script.js` mengirim pesan pengguna ke endpoint `/api/chat` di Flask.
- `app.py` meneruskan pesan tersebut ke Gemini API menggunakan library `google-generativeai`.
- Balasan dari Gemini dikirim balik ke browser dan ditampilkan sebagai bubble chat.
- Riwayat percakapan disimpan sementara di memori server (akan hilang saat server di-restart, dan tidak membedakan banyak pengguna sekaligus — cukup untuk belajar/demo, bukan untuk produksi).

## Pengembangan Lanjutan (opsional)
- Tambah session per-pengguna (misalnya dengan Flask session atau database) agar bisa dipakai banyak orang sekaligus.
- Deploy ke hosting seperti Render, Railway, atau PythonAnywhere agar bisa diakses publik.
- Tambah fitur riwayat percakapan tersimpan permanen (database SQLite/PostgreSQL).
- Ganti model di `app.py` bagian `genai.GenerativeModel("gemini-2.0-flash")` sesuai kebutuhan (misalnya `gemini-1.5-pro` untuk respons lebih kompleks).

## Keamanan
- Jangan pernah menaruh API key langsung di kode atau mengunggahnya ke GitHub publik.
- Gunakan file `.env` + library `python-dotenv` jika ingin lebih rapi (perlu tambahan setup).