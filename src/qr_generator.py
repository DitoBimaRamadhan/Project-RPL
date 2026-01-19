"""
Pembuat Kode QR (QR Code Generator)
Aplikasi untuk membuat kode QR dari teks atau URL
"""

import os
from pathlib import Path

try:
    import qrcode
    QRCODE_AVAILABLE = True
except ImportError:
    QRCODE_AVAILABLE = False


def generate_qr_code(data, filename, box_size=10, border=4):
    """
    Membuat kode QR dari data tertentu dan menyimpannya sebagai file
    
    Args:
        data (str): Teks atau URL untuk dikodekan
        filename (str): Nama file untuk menyimpan QR code
        box_size (int): Ukuran box QR code (default: 10)
        border (int): Ukuran border QR code (default: 4)
    
    Returns:
        bool: True jika berhasil, False jika gagal
    
    Raises:
        ValueError: Jika data kosong
        ImportError: Jika library qrcode tidak terinstall
    """
    if not QRCODE_AVAILABLE:
        raise ImportError("Library 'qrcode' tidak terinstall. Jalankan: pip install qrcode[pil]")
    
    if not data or not data.strip():
        raise ValueError("Data tidak boleh kosong!")
    
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=box_size,
            border=border,
        )
        qr.add_data(data)
        qr.make(fit=True)
        
        image = qr.make_image(fill_color="black", back_color="white")
        image.save(filename)
        
        return True
    except Exception as e:
        raise Exception(f"Error membuat QR code: {e}")


def get_valid_filename(filename):
    """
    Memvalidasi dan memberikan nama file default jika diperlukan
    
    Args:
        filename (str): Nama file yang diinginkan
    
    Returns:
        str: Nama file yang valid
    """
    if not filename or not filename.strip():
        return "qrcode.png"
    
    # Pastikan file memiliki ekstensi .png
    if not filename.lower().endswith('.png'):
        filename += '.png'
    
    return filename


def play_qr_generator():
    """
    Fungsi utama untuk aplikasi pembuat QR code
    """
    print("=" * 40)
    print("    PEMBUAT KODE QR")
    print("=" * 40)
    
    # Buat folder output jika belum ada
    output_dir = "qr_codes"
    Path(output_dir).mkdir(exist_ok=True)
    
    while True:
        try:
            data = input("\nMasukkan teks atau URL: ").strip()
            
            if not data:
                print("⚠️  Data tidak boleh kosong!")
                continue
            
            filename = input("Masukkan nama file (default: qrcode.png): ").strip()
            filename = get_valid_filename(filename)
            
            # Simpan di folder qr_codes
            full_path = os.path.join(output_dir, filename)
            
            generate_qr_code(data, full_path)
            print(f"✅ Kode QR berhasil disimpan sebagai '{full_path}'")
            
        except ImportError as e:
            print(f"❌ Error: {e}")
            break
        except ValueError as e:
            print(f"⚠️  Error: {e}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        again = input("\nBuat QR code lagi? (y/n): ").lower()
        if again != 'y':
            print("Terima kasih!")
            break


if __name__ == "__main__":
    play_qr_generator()
