# WhatMyUA Scraper Tool

Tool CLI sederhana untuk melakukan scraping dan eksplorasi **User-Agent** serta data device dari [WhatMyUserAgent](https://whatmyuseragent.com).

> **Educational Purpose Only**

---

## ✨ Features

- 🔍 Mencari device berdasarkan nama atau keyword
- 📱 Eksplorasi daftar device
- 🧩 Deteksi model device dari User-Agent
- 📋 Menampilkan daftar User-Agent dengan pagination
- ⭐ Menyimpan User-Agent ke Favorites
- 📊 Melihat statistik Favorites
- 💾 Export User-Agent ke format `.txt`
- 📄 Export User-Agent ke format `.json`
- 🚀 Progress bar saat mengambil data
- 🧹 Tampilan CLI sederhana dan ringan

---

## 📦 Requirements

Pastikan Python sudah terinstall.

Install library yang dibutuhkan:

```bash
pip install requests beautifulsoup4
```

---

## 🚀 Installation

Clone repository:

```bash
git clone https://github.com/username/whatmyua-scraper-tool.git
```

Masuk ke folder project:

```bash
cd whatmyua-scraper-tool
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Jalankan tool:

```bash
python main.py
```

---

## 🖥️ Menu

Setelah program dijalankan, tersedia beberapa menu:

```text
1. Cari Device
2. Favorites
3. Stats
4. Exit
```

### 1. Cari Device

Gunakan menu ini untuk mencari device.

Contoh:

```text
-> Masukkan device: samsung
```

Tool akan mengambil daftar device yang tersedia.

---

### 2. Favorites

Menampilkan User-Agent yang telah ditambahkan ke Favorites.

---

### 3. Stats

Menampilkan statistik sederhana seperti jumlah User-Agent yang tersimpan di Favorites.

---

## 📱 User-Agent Explorer

Setelah memilih device, tool akan mengambil data User-Agent dan mendeteksi model device.

Contoh model yang dapat ditampilkan:

```text
->  1. SM-G991B
->  2. SM-A525F
```

Data User-Agent ditampilkan menggunakan sistem pagination.

---

## 📄 Pagination

User-Agent ditampilkan sebanyak **10 data per halaman**.

Menu pagination:

```text
1. Next Page
2. Prev Page
3. Pilih Useragent
4. Favorite semua
5. Export
6. Menu
```

### Pilih User-Agent

Kamu dapat memilih beberapa User-Agent sekaligus.

Contoh:

```text
-> Pilih (contoh 1,2,3): 1,2,3
```

---

## 💾 Export Data

Data dapat disimpan ke folder:

```text
UseragentScraper/
```

File yang dihasilkan:

```text
UseragentScraper/
├── terpilih.txt
├── terpilih.json
├── ekspor.txt
└── ekspor.json
```

Format yang tersedia:

- `.txt`
- `.json`

---

## 📁 Project Structure

```text
.
├── main.py
├── README.md
└── UseragentScraper/
    ├── *.txt
    └── *.json
```

---

## ⚠️ Disclaimer

Tool ini dibuat untuk **tujuan edukasi dan pembelajaran scraping**.

Gunakan tool ini secara bertanggung jawab dan pastikan mematuhi:

- Terms of Service website
- Robots Policy
- Peraturan dan hukum yang berlaku

Developer tidak bertanggung jawab atas penyalahgunaan tool ini.

---

## 👨‍💻 Author

**s.fajar15**

Version: `1.0`

Created: `2026`

License: **MIT — Free for personal use**
