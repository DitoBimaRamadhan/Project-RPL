# 📦 Panduan Instalasi Lengkap & Troubleshooting

Panduan step-by-step untuk menginstall dan menjalankan Koleksi Game Python di berbagai sistem operasi.

---

## 📋 Daftar Isi
1. [Quick Start](#quick-start)
2. [Instalasi Python](#instalasi-python)
3. [Download & Setup Project](#download--setup-project)
4. [Install Dependencies](#install-dependencies)
5. [Verifikasi Instalasi](#verifikasi-instalasi)
6. [Menjalankan Aplikasi](#menjalankan-aplikasi)
7. [Troubleshooting](#troubleshooting)

---

## 🚀 Quick Start

Jika sudah ada Python 3.7+, jalankan ini di terminal:

```bash
cd "Project RPL"
pip install -r requirements.txt
python src/main.py
```

**Selesai!** Nikmati gamenya! 🎮

---

## ✅ Prasyarat

### Sistem Operasi
- ✅ Windows 7/8/10/11
- ✅ macOS 10.9+
- ✅ Linux (semua distribusi: Ubuntu, Fedora, CentOS, Debian, dll)

### Software Requirements
- **Python:** 3.7 atau lebih tinggi (tested on 3.7, 3.8, 3.9, 3.10, 3.11, 3.12)
- **pip:** Package manager (included dengan Python)
- **Terminal/Command Prompt:** Untuk menjalankan command

---

## 🐍 Instalasi Python

### ⊞ Windows

#### Method 1: Download Installer (Recommended)

1. **Kunjungi** https://www.python.org/downloads/
2. **Klik** tombol kuning "Download Python 3.11" (atau versi terbaru)
3. **Jalankan** installer (`.exe` file)
4. **PENTING:** ✅ Centang "Add Python to PATH" di bagian bawah
5. **Klik** "Install Now" atau "Customize" untuk opsi lebih
6. **Tunggu** hingga selesai

#### Method 2: Microsoft Store (Windows 10/11)

1. **Buka** Microsoft Store
2. **Search** "Python"
3. **Pilih** "Python 3.11" (resmi dari Python.org)
4. **Klik** "Install"
5. **Tunggu** hingga selesai

#### Method 3: Chocolatey Package Manager

Jika sudah install Chocolatey:

```powershell
choco install python
```

#### Verifikasi Windows

```powershell
python --version
pip --version
```

---

### 🍎 macOS

#### Method 1: Homebrew (Recommended)

```bash
# Install Homebrew jika belum ada
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python@3.11

# Verify
python3 --version
```

#### Method 2: Download Installer

1. **Kunjungi** https://www.python.org/downloads/macos/
2. **Download** "macOS 64-bit universal2 installer"
3. **Jalankan** DMG file
4. **Follow** installer steps

#### Method 3: MacPorts

```bash
sudo port install python311
```

#### Verifikasi macOS

```bash
python3 --version
pip3 --version
```

---

### 🐧 Linux (Ubuntu/Debian)

```bash
# Update package lists
sudo apt update

# Install Python 3.11 & pip
sudo apt install python3.11 python3-pip

# Verifikasi
python3.11 --version
pip3 --version
```

**Jika ada error permission:**

```bash
sudo apt install python3-pip --fix-missing
```

---

### 🐧 Linux (Fedora/RHEL/CentOS)

```bash
# Install Python 3.11 & pip
sudo dnf install python3.11 python3-pip

# Verifikasi
python3.11 --version
pip3 --version
```

---

## 📥 Download & Setup Project

### Method 1: Download ZIP (Easiest)

1. **Download** project as ZIP file
2. **Extract** to folder of choice (contoh: `C:\Users\YourName\Desktop\`)
3. **Open** folder `Project RPL`

### Method 2: Clone dengan Git

Jika sudah install Git:

```bash
git clone <repository-url>
cd "Project RPL"
```

### Verifikasi Struktur Folder

Pastikan struktur seperti ini setelah extract:

```
Project RPL/
├── src/                          # Source code utama
│   ├── __init__.py
│   ├── main.py                  # Entry point
│   ├── dice_game.py
│   ├── number_game.py
│   ├── rock_paper_scissors.py
│   └── qr_generator.py
├── tests/                        # Unit tests
│   ├── __init__.py
│   └── test_games.py
├── docs/                         # Dokumentasi
│   ├── EXAMPLE_OUTPUT.md
│   ├── GAME_DOCUMENTATION.md
│   └── INSTALLATION_GUIDE.md
├── requirements.txt              # Dependencies
├── README.md                     # Project overview
├── config.py                     # Config file
└── ... (other files)
```

---

## 📦 Install Dependencies

### Method 1: Automatic (Recommended)

Dari folder `Project RPL`, jalankan:

```bash
pip install -r requirements.txt
```

Atau jika ada permission issues:

```bash
pip install --user -r requirements.txt
```

### Method 2: Manual Install

Jika method 1 tidak berhasil:

```bash
# QR Code Library (wajib untuk QR generator)
pip install qrcode[pil]==7.4.2

# Image processing library
pip install Pillow==10.1.0

# Testing framework (opsional)
pip install pytest==7.4.3
pip install pytest-cov==4.1.0
```

### Method 3: Virtual Environment (Best Practice)

Untuk isolation yang lebih baik:

#### Windows:
```powershell
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### macOS/Linux:
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Handling Common Installation Issues

#### Issue: "pip command not found"

**Windows:**
```powershell
python -m pip install -r requirements.txt
```

**macOS/Linux:**
```bash
python3 -m pip install -r requirements.txt
```

#### Issue: "Permission denied"

```bash
# Install as current user (recommended)
pip install --user -r requirements.txt
```

#### Issue: "SSL Certificate Error"

```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

#### Issue: Slow download

```bash
# Upgrade pip first
pip install --upgrade pip

# Then install requirements
pip install -r requirements.txt -v
```

#### Issue: Behind Corporate Proxy

```bash
pip install -r requirements.txt -proxy [user:passwd@]proxy.server:port
```

---

## ✔️ Verifikasi Instalasi

### Check All Packages

```bash
pip list
```

Expected output should include:
```
qrcode                    7.4.2
Pillow                    10.1.0
pytest                    7.4.3
pytest-cov                4.1.0
```

### Verify Specific Packages

```bash
# Check qrcode
python -c "import qrcode; print('✅ qrcode OK')"

# Check Pillow
python -c "from PIL import Image; print('✅ Pillow OK')"

# Check pytest
python -m pytest --version
```

### Test All Imports

Create file `test_imports.py`:

```python
#!/usr/bin/env python3
"""Verify all required imports work"""

import sys

tests = [
    ("qrcode", "import qrcode"),
    ("PIL", "from PIL import Image"),
    ("pytest", "import pytest"),
    ("random", "import random"),
    ("os", "import os"),
]

print("Testing imports...\n")
all_ok = True

for name, code in tests:
    try:
        exec(code)
        print(f"✅ {name}")
    except ImportError as e:
        print(f"❌ {name}: {e}")
        all_ok = False

if all_ok:
    print("\n✅ All imports verified!")
    sys.exit(0)
else:
    print("\n❌ Some imports failed. Run: pip install -r requirements.txt")
    sys.exit(1)
```

Run it:
```bash
python test_imports.py
```

---

## 🚀 Menjalankan Aplikasi

### Menu Utama (Recommended)

```bash
# Navigate ke project folder
cd /path/to/Project\ RPL

# Run main menu
python src/main.py
```

If prompt appears asking to choose a game, you're good! ✅

### Individual Games

```bash
# Dice Game
python src/dice_game.py

# Number Guessing Game
python src/number_game.py

# Rock Paper Scissors
python src/rock_paper_scissors.py

# QR Code Generator (requires PIL/qrcode)
python src/qr_generator.py
```

### Running Unit Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run with coverage report
python -m pytest tests/ --cov=src --cov-report=html

# Run specific test file
python -m pytest tests/test_games.py -v

# Run specific test class
python -m pytest tests/test_games.py::TestDiceGame -v

# Run specific test method
python -m pytest tests/test_games.py::TestDiceGame::test_roll_dice_returns_tuple -v
```

---

## 🐛 Troubleshooting Guide

### Problem 1: "ModuleNotFoundError: No module named 'qrcode'"

**Cause:** qrcode library not installed

**Solution:**
```bash
pip install qrcode[pil]
```

---

### Problem 2: "No module named 'PIL'"

**Cause:** Pillow not installed

**Solution:**
```bash
pip install Pillow
```

---

### Problem 3: "Python command not found" (Windows)

**Cause:** Python not added to PATH during installation

**Solution 1 (Easy):** Reinstall Python
- Download Python from python.org
- **IMPORTANT:** ✅ Check "Add Python to PATH"
- Run installer

**Solution 2:** Use Python launcher
```powershell
py -3 src/main.py
```

**Solution 3:** Manual PATH addition
- Windows Settings → System → Advanced system settings
- → Environment Variables → Edit PATH
- → Add Python folder (e.g., `C:\Python311`)

---

### Problem 4: "ModuleNotFoundError: No module named 'src'"

**Cause:** Not running from project root directory

**Solution:**
```bash
# Make sure you're in the Project RPL folder
cd /path/to/Project\ RPL

# Then run
python src/main.py
```

---

### Problem 5: "Permission denied" (Linux/macOS)

**Cause:** Insufficient file permissions

**Solution:**
```bash
# Install as user (recommended)
pip install --user -r requirements.txt

# Or use virtual environment (better)
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

### Problem 6: QR Code not generating

**Cause:** File permission or missing dependencies

**Solutions:**
1. Install Pillow: `pip install Pillow`
2. Use accessible folder (Desktop, Documents, Home)
3. Check disk space: `df -h`
4. Use absolute path instead of relative

---

### Problem 7: Tests not running

**Error:** "ModuleNotFoundError: No module named 'pytest'"

**Solution:**
```bash
pip install pytest pytest-cov
python -m pytest tests/ -v
```

---

### Problem 8: "COMMAND NOT FOUND"

Check which Python version you're running:

**Windows:**
```powershell
python --version
py --version
py -3 --version
```

**macOS/Linux:**
```bash
python --version
python3 --version
python3.11 --version
```

Use the correct command:
```bash
python3 src/main.py      # if only python3 works
python src/main.py       # if python works
py src/main.py          # Windows if others don't work
```

---

## 🆘 Advanced Diagnostics

### Run Diagnostic Script

Create file `diagnose.py`:

```python
import sys
import os
import platform

print("=" * 60)
print("PYTHON ENVIRONMENT DIAGNOSTIC")
print("=" * 60)

print(f"\nOS: {platform.system()} {platform.release()}")
print(f"Python Version: {sys.version}")
print(f"Python Executable: {sys.executable}")
print(f"Current Directory: {os.getcwd()}")

print("\n" + "=" * 60)
print("INSTALLED PACKAGES")
print("=" * 60)
os.system("pip list" if sys.platform != "win32" else "pip list")

print("\n" + "=" * 60)
print("IMPORT TESTS")
print("=" * 60)

modules = ['random', 'os', 'sys', 'qrcode', 'PIL', 'pytest']
for module in modules:
    try:
        __import__(module)
        print(f"✅ {module}")
    except ImportError as e:
        print(f"❌ {module} - {e}")

print("\n" + "=" * 60)
```

Run:
```bash
python diagnose.py
```

### Full Virtual Environment Reset

If everything is broken, nuclear option:

**Windows:**
```powershell
# Remove old venv
rmdir /s venv

# Create fresh venv
python -m venv venv
venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

**macOS/Linux:**
```bash
# Remove old venv
rm -rf venv

# Create fresh venv
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 📞 Getting Help

If still stuck:

1. ✅ **Read docs/** folder thoroughly
2. ✅ **Run diagnostic script** above
3. ✅ **Check Python version:** `python --version` (must be 3.7+)
4. ✅ **Update pip:** `pip install --upgrade pip`
5. ✅ **Try virtual environment** approach
6. ✅ **Check internet connection** for first install
7. ✅ **Check disk space:** enough to install packages

---

## 📚 Additional Resources

- **Python.org:** https://www.python.org
- **pip documentation:** https://pip.pypa.io
- **qrcode library:** https://github.com/lincolnloop/python-qrcode
- **Pillow library:** https://python-pillow.org
- **pytest documentation:** https://docs.pytest.org

---

**Last Updated:** January 2026  
**Python:** 3.7+ (Tested on 3.7, 3.8, 3.9, 3.10, 3.11, 3.12)  
**Status:** ✅ Production Ready
