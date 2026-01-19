# Panduan Instalasi & Setup - Koleksi Game Python

## 📋 Daftar Isi
1. [Prasyarat Sistem](#prasyarat-sistem)
2. [Instalasi Python](#instalasi-python)
3. [Setup Project](#setup-project)
4. [Verifikasi Instalasi](#verifikasi-instalasi)
5. [Troubleshooting](#troubleshooting)

---

## Prasyarat Sistem

### Minimum Requirements
| Komponen | Minimum | Recommended |
|----------|---------|-------------|
| OS | Windows 7, macOS 10.12, Ubuntu 16.04 | Windows 10+, macOS 10.15+, Ubuntu 20.04+ |
| RAM | 512 MB | 2 GB |
| Disk Space | 500 MB | 1 GB |
| CPU | Dual Core | Quad Core |

### Network
- Internet untuk instalasi (hanya pertama kali)
- Afterward: Dapat offline

---

## Instalasi Python

### Windows

#### Method 1: Official Installer (Recommended)

1. **Download Python**
   - Kunjungi: https://www.python.org/downloads/
   - Download Python 3.11+ untuk Windows

2. **Install Python**
   - Jalankan installer
   - ⚠️ PENTING: Centang "Add Python to PATH"
   - Pilih "Install for all users" (optional)
   - Klik "Install Now"

3. **Verifikasi Instalasi**
   ```cmd
   python --version
   pip --version
   ```

#### Method 2: Windows Package Manager (Winget)

```powershell
winget install Python.Python.3.11
```

#### Method 3: Chocolatey

```powershell
choco install python
```

### macOS

#### Method 1: Homebrew (Recommended)

```bash
# Install Homebrew (if needed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python@3.11
```

#### Method 2: Official Installer

1. Download dari: https://www.python.org/downloads/macos/
2. Jalankan installer
3. Ikuti wizard

#### Method 3: MacPorts

```bash
sudo port install python311
```

### Linux

#### Ubuntu/Debian

```bash
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip
```

#### Fedora/RHEL

```bash
sudo dnf install python3.11 python3-pip
```

#### Arch

```bash
sudo pacman -S python pip
```

---

## Setup Project

### Step 1: Persiapan Folder

```bash
# Windows
cd D:\KULIAH\Semester 3\Rekayasa Perangkat Lunak Lanjutan dan Desain Sistem\Tugas\Project RPL

# macOS/Linux
cd ~/path/to/Project\ RPL
```

### Step 2: Verifikasi Struktur Folder

Pastikan struktur folder sudah benar:
```
Project RPL/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── dice_game.py
│   ├── number_game.py
│   ├── rock_paper_scissors.py
│   └── qr_generator.py
├── tests/
│   └── test_games.py
├── docs/
│   ├── GAME_DOCUMENTATION.md
│   └── INSTALLATION_GUIDE.md
├── requirements.txt
└── README.md
```

### Step 3: Buat Virtual Environment (Optional tapi Recommended)

#### Windows
```cmd
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

**Output jika berhasil:**
```
(venv) C:\path\to\Project RPL>
```

### Step 4: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

**Output:**
```
Collecting qrcode[pil]==7.4.2
  Downloading qrcode-7.4.2-py3-none-any.whl (46 kB)
Collecting Pillow==10.1.0
  Downloading Pillow-10.1.0-cp311-...
Installing collected packages: qrcode, Pillow
Successfully installed qrcode-7.4.2 Pillow-10.1.0
```

---

## Verifikasi Instalasi

### Test 1: Python Version

```bash
python --version
# Expected output: Python 3.x.x
```

### Test 2: Pip Installation

```bash
pip list
```

**Expected output harus termasuk:**
```
Package       Version
------------- ---------
Pillow        10.1.0
pip           23.x.x
qrcode        7.4.2
setuptools    xx.x.x
```

### Test 3: Import Test

```bash
python -c "import qrcode; print('QRCode OK')"
python -c "from PIL import Image; print('PIL OK')"
```

**Expected:** 
```
QRCode OK
PIL OK
```

### Test 4: Run Menu Test

```bash
cd src
python main.py
```

**Expected:** Menu utama akan muncul

### Test 5: Run Tests

```bash
python -m unittest tests/test_games.py -v
```

**Expected output:**
```
test_computer_choice_valid (tests.test_games.TestRockPaperScissors) ... ok
test_determine_winner_draw (tests.test_games.TestRockPaperScissors) ... ok
...
Ran 20 tests in 0.005s
OK
```

---

## Quick Start Checklist

- [ ] Python 3.7+ terinstall
- [ ] pip terinstall
- [ ] Project folder terdownload/clone
- [ ] Virtual environment dibuat (opsional)
- [ ] Virtual environment diactivate (jika dibuat)
- [ ] requirements.txt sudah diinstall
- [ ] Test import berhasil
- [ ] Menu bisa dibuka
- [ ] Unit tests berjalan

---

## Menjalankan Project

### Cara 1: Menu Interaktif (Recommended)

```bash
cd src
python main.py
```

Kemudian pilih game yang ingin dimainkan:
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
Pilih game (0-4): 
```

### Cara 2: Menjalankan Game Individual

```bash
# Dari folder project root
python src/dice_game.py
python src/number_game.py
python src/rock_paper_scissors.py
python src/qr_generator.py
```

### Cara 3: Menjalankan Tests

```bash
# Semua tests
python -m unittest tests/test_games.py -v

# Specific test class
python -m unittest tests.test_games.TestDiceGame -v

# Dengan pytest (jika terinstall)
pytest tests/ -v
```

---

## Environment Customization

### Mengubah Project Path di Windows

Jika project berada di lokasi berbeda:

```cmd
cd C:\path\to\your\project
python src/main.py
```

### Menggunakan Python dari Virtual Environment

Jika menggunakan venv, pastikan selalu activate:

```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Install Development Tools (Optional)

Jika ingin contribute atau develop lebih lanjut:

```bash
pip install pytest pytest-cov pylint black
```

---

## Troubleshooting

### Error: "Python is not recognized"

**Penyebab:** Python path tidak di-add ke PATH

**Solusi:**
1. Uninstall Python
2. Install ulang dengan centang "Add Python to PATH"
3. Atau tambahkan PATH secara manual:
   - Windows: Control Panel → System → Environment Variables
   - Tambahkan: `C:\Program Files\Python311`

### Error: "No module named 'pip'"

**Penyebab:** pip tidak terinstall

**Solusi:**
```bash
python -m ensurepip --upgrade
pip --version
```

### Error: "No module named 'qrcode'"

**Penyebab:** requirements belum diinstall

**Solusi:**
```bash
pip install -r requirements.txt
```

### Error: "PIL module not found"

**Penyebab:** Pillow tidak terinstall dengan benar

**Solusi:**
```bash
pip uninstall Pillow
pip install Pillow==10.1.0
```

### Error: "Permission denied" (macOS/Linux)

**Penyebab:** Tidak ada permission untuk folder

**Solusi:**
```bash
sudo chown -R $USER ~/path/to/project
```

### ImportError: DLL load failed (Windows)

**Penyebab:** Library dependencies tidak lengkap

**Solusi:**
1. Reinstall Pillow: `pip install --force-reinstall Pillow`
2. Atau install: `pip install Pillow-10.1.0 --no-cache-dir`

### Test Fails

**Debug:**
```bash
# Run single test dengan output detail
python -m unittest tests.test_games.TestDiceGame.test_roll_dice_returns_tuple -v

# Dengan traceback detail
python -m unittest tests.test_games -v 2>&1
```

---

## Deactivate Virtual Environment

Jika menggunakan venv dan ingin meninggalkannya:

```bash
# Windows
deactivate

# macOS/Linux
deactivate
```

---

## Uninstall Project

```bash
# Windows
rmdir /s /q "D:\path\to\Project RPL"

# macOS/Linux
rm -rf ~/path/to/Project\ RPL
```

---

## Verify Installation

### Complete Test Suite

```bash
# 1. Check Python
python --version

# 2. Check pip
pip --version

# 3. Check packages
pip list | grep -E "(qrcode|Pillow)"

# 4. Import test
python -c "import qrcode; from PIL import Image; print('All OK')"

# 5. Run menu
cd src && python main.py
# (test menu dapat dibuka, keluar dengan pilih 0)
```

---

## Next Steps

Setelah instalasi berhasil:
1. Baca [README.md](../README.md) untuk overview
2. Lihat [GAME_DOCUMENTATION.md](./GAME_DOCUMENTATION.md) untuk detail game
3. Coba main setiap game
4. Jalankan tests untuk verifikasi
5. Explore source code di folder `src/`

---

## Support & Help

Jika ada masalah:
1. Check Troubleshooting section
2. Baca README.md FAQ
3. Periksa dokumentasi game di docs/
4. Jalankan test untuk diagnosa

---

**Last Updated:** Januari 2026  
**For:** Tugas RPL Semester 3
