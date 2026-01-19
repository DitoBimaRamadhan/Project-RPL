# 🎮 Detail Teknis Setiap Game

Dokumentasi detail tentang implementasi, algoritma, dan cara kerja setiap game.

---

## 📑 Daftar Isi
1. [Game Lempar Dadu](#1-game-lempar-dadu)
2. [Game Tebak Angka](#2-game-tebak-angka)
3. [Gunting Batu Kertas](#3-gunting-batu-kertas)
4. [QR Code Generator](#4-qr-code-generator)

---

## 1. 🎲 Game Lempar Dadu (Dice Rolling Game)

### File Source
- `src/dice_game.py`

### Deskripsi
Game simulasi melempar dua dadu standar (masing-masing 1-6). Pemain dapat melempar dadu berkali-kali dan melihat hasilnya.

### Fitur Utama
- ✅ Dua dadu acak independen
- ✅ Menampilkan nilai setiap dadu
- ✅ Menampilkan total
- ✅ Dapat dimainkan unlimited rounds
- ✅ Input validation

### Algoritma
```python
1. Import random module
2. Generate dua angka acak (1-6)
3. Tampilkan nilai setiap dadu
4. Hitung dan tampilkan total
5. Tanya user untuk lemparan berikutnya
6. Repeat sampai user berhenti
```

### Function API

#### `roll_dice() -> tuple[int, int]`
Lempar dua dadu dan return hasilnya.

```python
dice1, dice2 = roll_dice()
# dice1: int (1-6)
# dice2: int (1-6)
```

#### `display_result(die1: int, die2: int) -> None`
Menampilkan hasil lemparan dengan formatting yang bagus.

```python
display_result(4, 6)  # Output: "Dadu 1: 4 | Dadu 2: 6\nTotal: 10"
```

### Kasus Khusus
- **Double (Kembar):** Ketika kedua dadu menunjukkan angka sama
- **Snake Eyes:** Ketika kedua dadu menunjukkan 1 (total 2)
- **Box Cars:** Ketika kedua dadu menunjukkan 6 (total 12) - Jackpot!

### Probabilitas Setiap Total
| Total | Kombinasi | Probability |
|---|---|---|
| 2 | (1,1) | 1/36 = 2.78% |
| 3 | (1,2), (2,1) | 2/36 = 5.56% |
| 4 | (1,3), (2,2), (3,1) | 3/36 = 8.33% |
| 5 | (1,4), (2,3), (3,2), (4,1) | 4/36 = 11.11% |
| 6 | (1,5), (2,4), (3,3), (4,2), (5,1) | 5/36 = 13.89% |
| 7 | (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) | 6/36 = 16.67% |
| 8 | (2,6), (3,5), (4,4), (5,3), (6,2) | 5/36 = 13.89% |
| 9 | (3,6), (4,5), (5,4), (6,3) | 4/36 = 11.11% |
| 10 | (4,6), (5,5), (6,4) | 3/36 = 8.33% |
| 11 | (5,6), (6,5) | 2/36 = 5.56% |
| 12 | (6,6) | 1/36 = 2.78% |

### Kompleksitas
- **Time:** O(1) - Operasi konstan
- **Space:** O(1) - Hanya menyimpan 2 nilai
- **Dependencies:** `random` (standard library)

---

## 2. 🎯 Game Tebak Angka (Number Guessing Game)

### File Source
- `src/number_game.py`

### Deskripsi
Game klasik tebak angka. Komputer memilih angka acak antara 1-100, pemain harus menebaknya. Sistem hint membantu mengarahkan tebakan.

### Fitur Utama
- ✅ Random number generation (1-100)
- ✅ Hint system (lebih tinggi/rendah)
- ✅ Counter jumlah percobaan
- ✅ Input validation
- ✅ Multiple rounds support

### Algoritma
```
1. Generate random number (1-100)
2. Set attempt counter = 0
3. Loop:
   a. Get user input (validate 1-100)
   b. Increment attempt counter
   c. Compare dengan angka rahasia:
      - If sama: Menang! Return attempts
      - If terlalu tinggi: Hint "lebih rendah"
      - If terlalu rendah: Hint "lebih besar"
4. Tanya main lagi?
```

### Function API

#### `generate_random_number(min=1, max=100) -> int`
Generate angka acak dalam range.

```python
num = generate_random_number()        # 1-100
num = generate_random_number(1, 50)   # 1-50
```

#### `give_hint(guess: int, secret: int) -> str`
Berikan hint berdasarkan tebakan.

```python
hint = give_hint(50, 75)   # "Terlalu rendah! Coba yang lebih besar."
hint = give_hint(50, 25)   # "Terlalu tinggi! Coba yang lebih kecil."
hint = give_hint(50, 50)   # "BENAR!"
```

#### `play_number_game() -> None`
Main game dengan UI interaktif.

### Strategi Optimal (Binary Search)
User yang cerdas bisa menebak angka 1-100 dalam **maximum 7 tebakan**:

```
Percobaan  | Tebakan | Range Tersisa | Probability
-----------|---------|---------------|-------------
1          | 50      | 1-50 atau 51-100 | 50%
2          | 25/75   | Setengah dari range | 25%
3          | 12/37/62/87 | ... | 12.5%
...
7          | ... | 1 angka | Guaranteed!
```

### Kasus Edge Cases
- ✅ Input non-numeric
- ✅ Angka di luar range (< 1 atau > 100)
- ✅ Multiple rounds dengan reset state

### Kompleksitas
- **Time:** O(log n) - Binary search optimal
- **Space:** O(1)
- **Dependencies:** `random` (standard library)

### Statistik
- **Average attempts:** ~4-5 untuk pemain casual
- **Best possible:** 1 (very lucky)
- **Worst case:** 100 (unlucky random picks)

---

## 3. ✂️ Gunting Batu Kertas (Rock Paper Scissors)

### File Source
- `src/rock_paper_scissors.py`

### Deskripsi
Permainan klasik Rock-Paper-Scissors melawan komputer. Komputer menggunakan strategi acak. Game bisa dimainkan multiple rounds dengan scoring.

### Fitur Utama
- ✅ Acak komputer choice
- ✅ Scoring system
- ✅ Multiple rounds
- ✅ Visual feedback (emoji)
- ✅ Input validation

### Aturan Game
```
Batu (b) 🪨  mengalahkan  Gunting (g) ✂️
Gunting (g) ✂️ mengalahkan Kertas (k) 📄
Kertas (k) 📄 mengalahkan  Batu (b) 🪨
```

### Function API

#### `get_computer_choice() -> str`
AI pilih secara acak (uniform distribution).

```python
computer_choice = get_computer_choice()  # 'rock', 'paper', atau 'scissors'
```

#### `determine_winner(player: str, computer: str) -> str`
Tentukan pemenang round.

```python
result = determine_winner('rock', 'scissors')  # 'win'
result = determine_winner('rock', 'rock')      # 'draw'
result = determine_winner('rock', 'paper')     # 'lose'
```

#### `play_rock_paper_scissors() -> None`
Main game dengan UI interaktif, score tracking, multiple rounds.

### AI Strategy
- **Komputer:** Memilih acak (50% setiap pilihan)
- **Non-exploitable:** Tidak bisa diprediksi
- **Fair:** Setiap choice punya peluang menang yang sama

### Probability Matrix

| Player | Rock | Paper | Scissors |
|--------|------|-------|----------|
| **Rock** | 33% Draw | 33% Lose | 33% Win |
| **Paper** | 33% Win | 33% Draw | 33% Lose |
| **Scissors** | 33% Lose | 33% Win | 33% Draw |

### Game Theory
- **Nash Equilibrium:** Bermain random adalah optimal strategy
- **No Strategy:** Setiap strategi konsisten bisa dikalahkan
- **Fair Game:** Dalam jangka panjang, semua pemain equal advantage

### Scoring System
```python
class Score:
    wins: int = 0      # Pemain menang
    losses: int = 0    # Pemain kalah
    draws: int = 0     # Seri
```

### Round Structure
```
1. Tampilkan nomor putaran
2. Minta input user (g/b/k)
3. Generate komputer choice
4. Determine winner
5. Update score
6. Tampilkan hasil
7. Lanjut ke putaran berikutnya atau selesai
```

### Kompleksitas
- **Time:** O(1) per round - Fixed logic
- **Space:** O(1) - Score storage
- **Rounds:** O(n) untuk n putaran

---

## 4. 📱 QR Code Generator

### File Source
- `src/qr_generator.py`

### Dependencies
- `qrcode` (library)
- `PIL` (Pillow)

### Deskripsi
Konversi teks atau URL menjadi QR Code yang dapat di-scan. Hasil disimpan sebagai file PNG.

### Fitur Utama
- ✅ Text to QR conversion
- ✅ URL support
- ✅ File save dengan nama custom
- ✅ Duplicate file detection
- ✅ Error handling

### Algoritma
```
1. Get user input (text/URL)
2. Get file name
3. Validate input
4. Generate QR code dari text
5. Check jika file sudah ada
6. Save ke PNG file
7. Tampilkan success message
8. Tanya user untuk generate lagi
```

### Function API

#### `generate_qr_code(data: str) -> qrcode.QRCode`
Generate QR code object dari text.

```python
qr = generate_qr_code("https://python.org")
```

#### `save_qr_code(qr: qrcode.QRCode, filename: str) -> bool`
Simpan QR code ke PNG file.

```python
success = save_qr_code(qr, "my_qr.png")
```

#### `play_qr_generator() -> None`
UI interaktif untuk generate dan save QR codes.

### QR Code Specification
| Aspek | Detail |
|---|---|
| Format | PNG Image |
| Size | 290 x 290 pixels (default) |
| Encoding | UTF-8 |
| Error Correction | Level L (7% recovery) |
| Color | Black on white |

### Data Capacity
| QR Version | Max Characters | Use Case |
|---|---|---|
| Version 1 | ~25 chars | Simple text |
| Version 3-5 | ~500-1000 chars | URLs |
| Version 10-20 | ~2000-4000 chars | Documents |

### File I/O Operations
```python
1. Check if file exists (os.path.exists)
2. Ask permission if duplicate (user input)
3. Save image (qr.save())
4. Verify save successful (file size > 0)
5. Display success message with path
```

### Error Handling
- ✅ Invalid filename characters
- ✅ File permission errors
- ✅ Disk space issues
- ✅ Invalid encoding

### Use Cases
1. **URL Shortening:** QR untuk link panjang
2. **WiFi Sharing:** QR dengan WiFi credentials
3. **Contact Info:** vCard dalam QR
4. **Product Labeling:** Barcode alternatif
5. **Event Tickets:** E-ticket QR

### Dependencies Details
```python
qrcode[pil]==7.4.2
  ├── qrcode: QR generation engine
  ├── PIL/Pillow: Image handling
  └── Optional features: [pil] untuk image output

Pillow==10.1.0
  ├── Image processing
  ├── PNG/JPG/BMP support
  └── Core untuk save() function
```

### Kompleksitas
- **Time:** O(n) - n adalah jumlah characters
- **Space:** O(1) - PNG size independent dari content
- **I/O:** O(file_size) untuk save operation

---

## 📊 Perbandingan Game

| Aspek | Dice | Number | RPS | QR |
|---|---|---|---|---|
| **Kompleksitas** | Very Low | Medium | Low | Medium |
| **Skill Required** | None | Strategy | Psychology | None |
| **Duration** | Variable | Variable | Fixed | One-shot |
| **Dependencies** | None | None | None | qrcode, PIL |
| **Learning Curve** | Instant | Instant | Instant | 5 min |
| **Playability** | Infinite | Infinite | Infinite | One-way |

---

## 🔧 Development Notes

### Common Improvements
- [ ] Difficulty levels
- [ ] Leaderboard system
- [ ] Save game state
- [ ] Sound effects
- [ ] GUI version
- [ ] Multiplayer support
- [ ] Stats tracking
- [ ] Achievement badges

### Performance Optimizations
- Random seeding untuk reproducible results
- Caching untuk QR codes yang sering digunakan
- Batch file operations

### Testing Coverage
- Unit tests untuk setiap game logic
- Integration tests untuk UI flow
- Edge case testing (invalid inputs, etc)

---

**Last Updated:** January 2026  
**Version:** 1.0.0
