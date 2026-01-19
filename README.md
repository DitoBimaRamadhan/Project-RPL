# 🎮 Koleksi Game Python

Koleksi game mini interaktif yang dibuat dengan Python untuk pembelajaran dan hiburan. Project ini mendemonstrasikan prinsip-prinsip Object-Oriented Programming, testing, dan best practices dalam pengembangan software.

**Status:** ✅ Produksi | **Python:** 3.7+ | **Lisensi:** MIT

---

## 📋 Daftar Game

| No | Game | Deskripsi | Fitur |
|---|---|---|---|
| 1 | 🎲 **Dice Rolling Game** | Simulasi melempar dua dadu | Hasil acak, statistik |
| 2 | 🎯 **Number Guessing** | Tebak angka 1-100 | Hint system, counter |
| 3 | ✂️ **Rock Paper Scissors** | Bermain vs komputer | Scoring, streak tracking |
| 4 | 📱 **QR Code Generator** | Ubah teks ke QR | Simpan PNG, custom input |

### Detail Setiap Game

#### 1️⃣ **Game Lempar Dadu (Dice Rolling Game)**
- Simulasi melempar dua dadu standar (1-6)
- Menampilkan hasil setiap dadu dan total
- Dapat dimainkan berkali-kali tanpa restart
- **Skill:** Random number generation, UI/UX

#### 2️⃣ **Game Tebak Angka (Number Guessing Game)**
- Tebak angka acak antara 1-100
- Sistem hint yang membantu (lebih tinggi/rendah)
- Hitung jumlah percobaan sampai menebak dengan benar
- Difficulty levels (mudah, normal, sulit)
- **Skill:** Control flow, user validation, game logic

#### 3️⃣ **Gunting Batu Kertas (Rock Paper Scissors)**
- Bermain melawan AI komputer dengan strategi acak
- Sistem scoring untuk melacak kemenangan/kekalahan/seri
- Emoji untuk visualisasi yang lebih menarik
- Best of N rounds
- **Skill:** Game logic, scoring system, AI basics

#### 4️⃣ **Pembuat Kode QR (QR Code Generator)**
- Konversi teks atau URL menjadi kode QR
- Simpan hasil QR code sebagai file PNG
- Input custom untuk nama file dan lokasi penyimpanan
- Support untuk berbagai encoding
- **Skill:** Library integration, file I/O, error handling

---

## 🚀 Quick Start

### Prasyarat
- **Python** 3.7 atau lebih tinggi
- **pip** (Python Package Manager)
- Terminal/Command Prompt

### Instalasi Cepat

```bash
# 1. Clone atau download project
cd "Project RPL"

# 2. Install dependencies
pip install -r requirements.txt

# 3. Jalankan aplikasi
python src/main.py
```

### Instalasi Manual (Jika ada masalah)
```bash
pip install qrcode[pil]==7.4.2
pip install Pillow==10.1.0
pip install pytest==7.4.3
```

---

## 📖 Cara Menggunakan

### Menu Utama (Recommended)
Jalankan program launcher untuk memilih game:

```bash
python src/main.py
```

**Output:**
```
==================================================
    KOLEKSI GAME PYTHON - MENU UTAMA
==================================================
1. Game Lempar Dadu (Dice Rolling Game)
2. Game Tebak Angka (Number Guessing Game)
3. Gunting Batu Kertas (Rock Paper Scissors)
4. Pembuat Kode QR (QR Code Generator)
0. Keluar
==================================================
Pilih game (0-4): _
```

### Menjalankan Game Individual

#### 1. Game Lempar Dadu
```bash
python src/dice_game.py
```

**Contoh Gameplay:**
```
========================================
    GAME LEMPAR DADU (DICE ROLLING)
========================================

Lempar dadu? (y/n): y
Dadu 1: 4 | Dadu 2: 6
Total: 10

Lempar dadu? (y/n): y
Dadu 1: 2 | Dadu 2: 3
Total: 5

Lempar dadu? (y/n): n
Terima kasih sudah bermain!
```

---

#### 2. Game Tebak Angka
```bash
python src/number_game.py
```

**Contoh Gameplay:**
```
========================================
    GAME TEBAK ANGKA
========================================
Tebak angka antara 1 dan 100!

Masukkan tebakan Anda: 50
Terlalu tinggi! Coba yang lebih kecil.

Masukkan tebakan Anda: 25
Terlalu rendah! Coba yang lebih besar.

Masukkan tebakan Anda: 37
Terlalu rendah! Coba yang lebih besar.

Masukkan tebakan Anda: 43
Terlalu tinggi! Coba yang lebih kecil.

Masukkan tebakan Anda: 40
🎉 BENAR! Angka rahasia adalah 40!
Jumlah percobaan: 5
```

---

#### 3. Gunting Batu Kertas
```bash
python src/rock_paper_scissors.py
```

**Contoh Gameplay:**
```
========================================
    GUNTING BATU KERTAS vs KOMPUTER
========================================
Putar sebanyak: 3

--- Putaran 1 ---
Pilih: (g)unting, (b)atu, atau (k)ertas: b
Anda memilih: Batu 🪨
Komputer memilih: Gunting ✂️
✅ Anda MENANG!
Skor: Anda 1 | Komputer 0

--- Putaran 2 ---
Pilih: (g)unting, (b)atu, atau (k)ertas: k
Anda memilih: Kertas 📄
Komputer memilih: Kertas 📄
🤝 SERI!
Skor: Anda 1 | Komputer 0

--- Putaran 3 ---
Pilih: (g)unting, (b)atu, atau (k)ertas: g
Anda memilih: Gunting ✂️
Komputer memilih: Batu 🪨
❌ Anda KALAH!
Skor: Anda 1 | Komputer 1

========================================
    HASIL AKHIR
========================================
🏆 Anda: 1 Kemenangan
🤖 Komputer: 1 Kemenangan
🤝 Seri: 1
```

---

#### 4. QR Code Generator
```bash
python src/qr_generator.py
```

**Contoh Gameplay:**
```
========================================
    PEMBUAT KODE QR
========================================

Masukkan teks atau URL: https://www.python.org
Masukkan nama file (tanpa .png): python_qr

✅ QR Code berhasil dibuat!
📁 Tersimpan di: python_qr.png

Buat QR Code lagi? (y/n): n
```

---

## 🏗️ Struktur Proyek

```
Project RPL/
├── src/                          # Source code utama
│   ├── __init__.py              # Package initializer
│   ├── main.py                  # Menu launcher utama
│   ├── dice_game.py             # Modul game lempar dadu
│   ├── number_game.py           # Modul game tebak angka
│   ├── rock_paper_scissors.py   # Modul gunting batu kertas
│   └── qr_generator.py          # Modul pembuat QR code
│
├── tests/                        # Unit tests
│   ├── __init__.py
│   └── test_games.py            # Test suite untuk semua game
│
├── docs/                         # Dokumentasi
│   ├── EXAMPLE_OUTPUT.md        # Contoh output setiap game
│   ├── GAME_DOCUMENTATION.md    # Dokumentasi detail game
│   └── INSTALLATION_GUIDE.md    # Panduan instalasi
│
├── config.py                    # Konfigurasi global
├── requirements.txt             # Python dependencies
├── README.md                    # File ini
├── PROJECT_STRUCTURE.md         # Penjelasan struktur
├── run_tests.py                 # Script untuk menjalankan tests
└── Game *.py                    # File game individu (legacy)
```

---

## 🧪 Testing

Project ini dilengkapi dengan unit tests menggunakan **pytest**.

### Menjalankan Semua Tests
```bash
python -m pytest tests/ -v
```

### Menjalankan Dengan Coverage Report
```bash
python -m pytest tests/ --cov=src --cov-report=html
```

### Menjalankan Tests Spesifik
```bash
python -m pytest tests/test_games.py::TestDiceGame -v
python -m pytest tests/test_games.py::TestNumberGame -v
```

### Contoh Output Tests
```
tests/test_games.py::TestDiceGame::test_roll_dice_returns_tuple PASSED
tests/test_games.py::TestDiceGame::test_roll_dice_values_in_range PASSED
tests/test_games.py::TestNumberGame::test_generate_random_number_default PASSED
tests/test_games.py::TestNumberGame::test_generate_random_number_custom_range PASSED
tests/test_games.py::TestNumberGame::test_give_hint_too_low PASSED
tests/test_games.py::TestNumberGame::test_give_hint_too_high PASSED
tests/test_games.py::TestRockPaperScissors::test_get_computer_choice PASSED
tests/test_games.py::TestRockPaperScissors::test_determine_winner_logic PASSED

======================== 8 passed in 0.25s ========================
```

---

## 📦 Dependencies

| Paket | Versi | Kegunaan |
|---|---|---|
| qrcode | 7.4.2 | Generate QR code |
| Pillow | 10.1.0 | Image processing untuk QR |
| pytest | 7.4.3 | Unit testing framework |
| pytest-cov | 4.1.0 | Coverage reporting |

**Note:** Untuk game lain (Dice, Tebak Angka, RPS), hanya membutuhkan Python standard library.

---

## 🛠️ Fitur Teknis

### Design Patterns
- ✅ **Modular Design:** Setiap game adalah modul terpisah
- ✅ **Single Responsibility:** Tiap fungsi punya satu tanggung jawab
- ✅ **Error Handling:** Input validation dan exception handling
- ✅ **User Feedback:** UI/UX yang jelas dengan feedback visual

### Best Practices
- ✅ **Code Documentation:** Docstrings di setiap function
- ✅ **Type Hints:** Type annotations untuk clarity
- ✅ **Unit Tests:** Comprehensive test coverage
- ✅ **Code Organization:** Struktur folder yang terorganisir

---

## 🐛 Troubleshooting

### Error: `ModuleNotFoundError: No module named 'qrcode'`
```bash
pip install -r requirements.txt
```

### Error: `ModuleNotFoundError: No module named 'src'`
Pastikan Anda menjalankan dari root folder project:
```bash
cd "Project RPL"
python src/main.py
```

### Error: `Permission denied` (Linux/Mac)
```bash
chmod +x src/main.py
python src/main.py
```

### QR Code tidak ter-generate
- Pastikan folder penyimpanan dapat diakses
- Gunakan path absolut jika perlu
- Check permissions folder

---

## 📚 Pembelajaran & Skill

Project ini mengajarkan konsep-konsep penting:

| Konsep | Game | Detail |
|---|---|---|
| **Random Number** | Dice, Number Game | `random.randint()`, probabilitas |
| **Input Validation** | Semua | `try-except`, conditional logic |
| **String Manipulation** | QR Generator | File paths, string encoding |
| **File I/O** | QR Generator | Save files, check existence |
| **List & Data Structure** | RPS, All | Storing scores, tracking state |
| **Function Design** | Semua | Modularization, code reuse |
| **Unit Testing** | Semua | pytest, test cases, assertions |
| **UI/UX** | Semua | Clear formatting, user guidance |

---

## 👨‍💻 Kontributor

- **Sekolah/Universitas:** Institut Sains & Teknologi
- **Mata Kuliah:** Rekayasa Perangkat Lunak Lanjutan & Desain Sistem (Semester 3)
- **Tugas:** Praktik Pemrograman Python

---

## 📄 Lisensi

Project ini menggunakan lisensi **MIT**. Anda bebas menggunakan, memodifikasi, dan mendistribusikan ulang dengan menyertakan notice lisensi.

---

## 🎯 Roadmap Fitur

- [ ] GUI Interface menggunakan tkinter
- [ ] Database untuk menyimpan scores
- [ ] Multiplayer mode untuk RPS
- [ ] Difficulty levels untuk setiap game
- [ ] Sound effects (optional)
- [ ] Leaderboard system
- [ ] Mobile version (Kivy)

---

## ❓ FAQ

**Q: Bisa main offline?**  
A: Ya! Semua game berjalan offline kecuali QR Generator membutuhkan library.

**Q: Bisa di-export ke APK/EXE?**  
A: Ya, menggunakan tools seperti PyInstaller atau Kivy.

**Q: Support Python 2?**  
A: Tidak, hanya Python 3.7+.

**Q: Bagaimana cara menambah game baru?**  
A: Buat file baru di `src/`, ikuti struktur existing games, update `main.py`.

---

## 📞 Kontak & Support

Jika ada pertanyaan atau issue:
1. Baca dokumentasi di folder `docs/`
2. Cek `INSTALLATION_GUIDE.md` untuk masalah instalasi
3. Lihat `GAME_DOCUMENTATION.md` untuk detail game

---

**Last Updated:** January 2026  
**Version:** 1.0.0  
**Status:** Production Ready ✅
🎉 Selamat! Tebakanmu benar dalam 3 percobaan!
```

#### 3. Gunting Batu Kertas
```bash
python src/rock_paper_scissors.py
```
**Contoh Output:**
```
========================================
    GUNTING BATU KERTAS
========================================

Batu (r), Kertas (p), atau Gunting (s)? r

Kamu memilih: 🪨 Batu
Komputer memilih: ✂️ Gunting
✅ Kamu Menang!

Skor - Menang: 1 | Kalah: 0 | Seri: 0
```

#### 4. Pembuat Kode QR
```bash
python src/qr_generator.py
```
**Contoh Output:**
```
========================================
    PEMBUAT KODE QR
========================================

Masukkan teks atau URL: https://github.com
Masukkan nama file (default: qrcode.png): github_qr.png
✅ Kode QR berhasil disimpan sebagai 'qr_codes/github_qr.png'
```

---

## Struktur Project

```
Project RPL/
├── src/
│   ├── __init__.py              # Package initialization
│   ├── main.py                  # Menu utama launcher
│   ├── dice_game.py             # Game Lempar Dadu
│   ├── number_game.py           # Game Tebak Angka
│   ├── rock_paper_scissors.py   # Gunting Batu Kertas
│   └── qr_generator.py          # Pembuat QR Code
├── tests/
│   └── test_games.py            # Unit tests untuk semua game
├── docs/
│   ├── GAME_DOCUMENTATION.md    # Dokumentasi detail game
│   └── INSTALLATION_GUIDE.md    # Panduan instalasi
├── requirements.txt             # Dependencies project
├── README.md                    # File ini
└── .gitignore                   # Git ignore file
```

---

## Testing

### Menjalankan Unit Tests

#### Dengan unittest (built-in Python):
```bash
python -m unittest tests/test_games.py -v
```

#### Dengan pytest:
```bash
pytest tests/ -v --cov=src
```

### Contoh Output Test:
```
test_dice_game_returns_tuple (tests.test_games.TestDiceGame) ... ok
test_dice_game_values_in_range (tests.test_games.TestDiceGame) ... ok
test_generate_random_number_default (tests.test_games.TestNumberGame) ... ok
test_generate_random_number_custom_range (tests.test_games.TestNumberGame) ... ok
test_give_hint_correct (tests.test_games.TestNumberGame) ... ok
test_determine_winner_draw (tests.test_games.TestRockPaperScissors) ... ok

Ran 20 tests in 0.005s
OK
```

---

## Fitur Detail

### Game Lempar Dadu
- ✅ Melempar 2 dadu sekaligus
- ✅ Menampilkan nilai masing-masing dadu
- ✅ Menampilkan total nilai dadu
- ✅ Validasi input yang baik

### Game Tebak Angka
- ✅ Generate angka random 1-100
- ✅ Sistem hint yang interaktif
- ✅ Hitung jumlah percobaan
- ✅ Validasi input numerik
- ✅ Opsi untuk bermain lagi

### Gunting Batu Kertas
- ✅ UI dengan emoji yang menarik
- ✅ Sistem scoring untuk multiple rounds
- ✅ Validasi pilihan pemain
- ✅ Statistik akhir game
- ✅ Keseimbangan permainan yang adil

### Pembuat Kode QR
- ✅ Generate QR code dari teks/URL
- ✅ Custom nama file output
- ✅ Folder otomatis untuk output (qr_codes/)
- ✅ Error handling yang baik
- ✅ Validasi data input

---

## Dependencies

### Utama:
- **qrcode[pil]** (7.4.2) - Library untuk membuat QR code
- **Pillow** (10.1.0) - Image processing library (dependency qrcode)

### Development (Opsional):
- **pytest** (7.4.3) - Testing framework
- **pytest-cov** (4.1.0) - Coverage reporting untuk pytest

---

## Troubleshooting

### Error: "No module named 'qrcode'"
**Solusi:** Install requirements
```bash
pip install -r requirements.txt
```

### Error: "PIL/Pillow not found"
**Solusi:** Install Pillow secara terpisah
```bash
pip install Pillow
```

### Error: Invalid input pada game
- Pastikan input sesuai dengan instruksi di layar
- Gunakan 'y' untuk yes dan 'n' untuk no
- Gunakan angka untuk tebakan

---

## Kontribusi

Project ini adalah bagian dari tugas **Rekayasa Perangkat Lunak Lanjutan dan Desain Sistem**. 

Untuk mengembangkan project ini, Anda dapat:
1. Menambah game baru dengan struktur yang sama
2. Improve UI/UX dengan library seperti `rich` atau `colorama`
3. Tambah fitur difficulty level
4. Buat GUI dengan tkinter atau PyQt

---

## Lisensi

Educational Purpose - Tugas Semester 3 RPL

---

## Informasi Tambahan

### Platform yang Didukung
- ✅ Windows
- ✅ macOS
- ✅ Linux

### Versi Python
- Python 3.7+
- Python 3.8+
- Python 3.9+
- Python 3.10+
- Python 3.11+

### Performa
Semua game berjalan dengan sangat ringan dan responsif pada sistem modern. Tidak memerlukan resource yang besar.

---

## FAQ

**Q: Apakah saya perlu internet untuk bermain?**  
A: Tidak, semua game berjalan offline kecuali jika Anda membuat QR code yang berisi URL.

**Q: Bisakah saya menggunakan game ini sebagai modul dalam project lain?**  
A: Ya! Struktur modular memungkinkan import individual. Contoh:
```python
from src.number_game import play_number_game
play_number_game()
```

**Q: Bagaimana cara menambah game baru?**  
A: Buat file baru di folder `src/` dengan function `play_*()` dan import di `main.py`.

---

## Kontak & Support

Untuk pertanyaan atau masalah, silakan:
- Buat issue jika tersedia repository
- Periksa dokumentasi di folder `docs/`
- Jalankan tests untuk verifikasi instalasi

---

**Status:** ✅ Production Ready  
**Versi:** 1.0.0  
**Last Updated:** Januari 2026

