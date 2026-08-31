# Tentang Situs — Suara Google Indonesia

> Halaman **"Tentang Situs"** ini menjelaskan siapa di balik
> dokumentasi **Suara Google Indonesia**, bagaimana kami bekerja,
> serta bagaimana standar **E-E-A-T** diterapkan pada setiap artikel.

```{eval-rst}
.. note::
   Berkas ``README.md`` ini sengaja dikecualikan dari build Sphinx
   (``conf.py → exclude_patterns``) sehingga tidak muncul di sidebar,
   melainkan tetap tampil sebagai *landing* repositori GitHub dan
   halaman khusus ``/README.html`` di Read the Docs.
```

---

## 🎯 Misi Kami

Memberikan dokumentasi **netral, akurat, dan dapat diverifikasi**
mengenai teknologi *Text-to-Speech* (TTS) Google di Indonesia —
mulai dari cara **download suara Google Translate**, membuat
*sound of text* dengan berbagai situs gratis, hingga integrasi
dengan WhatsApp (nada dering & notifikasi sebut nama).

## 👥 Tim Editorial Suara Google

| Peran | Tanggung Jawab |
|---|---|
| **Penulis Utama** | Menyusun tutorial berdasarkan uji coba langsung di Android & desktop. |
| **Editor Teknis** | Memverifikasi langkah-langkah, sintaks *Developer Tools*, dan API endpoint. |
| **Peninjau Bahasa** | Menjaga gaya bahasa Indonesia yang baku, ramah, dan mudah dipahami pemula. |
| **Penjamin Kualitas** | Memastikan setiap artikel mencantumkan referensi & tanggal pembaruan. |

```{tip}
Ingin berkontribusi? Silakan membuka *Pull Request* di repositori
dengan format penamaan ``cara-*.md`` agar otomatis terdeteksi oleh
*toctree* utama.
```

## 📐 Standar E-E-A-T yang Kami Terapkan

### 1. Experience — Pengalaman Nyata
- Setiap tutorial telah diuji pada **Chrome ≥ 100** di Windows,
  **Android 12+**, dan **iOS 15+**.
- Versi aplikasi dan situs yang digunakan dicantumkan secara eksplisit
  (contoh: *Voice of Text 2022*, *Narrator's Voice 5.x*, *Shouter 4.x*).

### 2. Expertise — Kedalaman Teknis
- Penjelasan mekanisme **Google Translate TTS** (endpoint
  `translate_tts`), peran *Developer Tools* tab *Network*, dan
  konsep *Speech Synthesis Markup Language* (SSML).
- Tabel perbandingan situs (Voiceoftext, Botika, Voicemaker,
  MyInstants, Uberduck, FakeYou) dengan kekuatan & keterbatasan
  masing-masing.

### 3. Authoritativeness — Sumber Terpercaya
- Tautan ke dokumentasi resmi [Google Cloud Text-to-Speech](https://cloud.google.com/text-to-speech),
  halaman [Google Translate](https://translate.google.com/), dan
  Play Store untuk aplikasi pihak ketiga.
- Referensi media tepercaya: Republika, Chip, Karinov, RSD dr Soebandi.

### 4. Trustworthiness — Transparansi
- Setiap halaman menyertakan **versi** dan **tanggal pembaruan**.
- Lisensi terbuka: **Creative Commons BY-SA 4.0**.
- Konten dipisahkan jelas antara **fakta**, **pendapat**, dan
  **peringatan** (menggunakan *admonition* `note`, `tip`, `warning`).

## 📚 Struktur Konten

```
suaragoogle.readthedocs/
├── index.md                  → Landing page + peta konten
├── tentang-suara-google.md   → Pengantar konsep TTS Google
├── cara-download-...         → Tutorial mengambil suara Google Translate
├── cara-sound-of-text-...    → Katalog situs & aplikasi SOT Indonesia
├── cara-buat-sound-of-...    → Pembuatan audio karakter (Doraemon)
├── cara-buat-nada-dering-... → Nada dering WA via Voice of Text
├── cara-buat-notifikasi-...  → Notifikasi WA sebut nama via Shouter
├── cara-terbaru-...          → Variasi SOT WhatsApp update 2022
└── README.md                 → Halaman "Tentang Situs" (Anda di sini)
```

## 🛠️ Tech Stack Dokumentasi

| Komponen | Versi | Keterangan |
|---|---|---|
| Sphinx | ≥ 7.0 | Generator dokumentasi |
| MyST Parser | ≥ 2.0 | Mendukung Markdown + ekstensi |
| Read the Docs Theme | ≥ 2.0 | Tampilan navigasi 3-level |
| sphinx-copybutton | ≥ 0.5 | Tombol *copy* untuk blok kode |
| Bahasa | `id` | Bahasa Indonesia (kode ISO 639-1) |

## 📜 Lisensi

```
Suara Google Indonesia © 2024–2026 — Tim Editorial Suara Google
Lisensi: Creative Commons Attribution-ShareAlike 4.0 International
         (CC BY-SA 4.0)

Anda bebas menyalin, mendistribusikan, dan mengubah karya ini untuk
keperluan non-komersial, selama mencantumkan kredit dan lisensi yang
sama.
```

## 📬 Kontak & Kontribusi

- **Pelaporan Kesalahan:** Buka *Issue* di repositori GitHub.
- **Permintaan Topik Baru:** Gunakan label `enhancement` pada *Issue*.
- **Kontak Redaksi:** `redaksi@suaragoogle.example.id`

---

> *"Buka kotak suara Google, bagikan ke siapa saja."*
