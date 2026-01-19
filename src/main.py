"""
Menu Utama - Launcher untuk semua game
"""

try:
    # Try relative imports first (when run as package)
    from .dice_game import play_dice_game
    from .number_game import play_number_game
    from .rock_paper_scissors import play_rock_paper_scissors
    from .qr_generator import play_qr_generator
except ImportError:
    # Fall back to absolute imports (when run directly)
    from dice_game import play_dice_game
    from number_game import play_number_game
    from rock_paper_scissors import play_rock_paper_scissors
    from qr_generator import play_qr_generator


def display_menu():
    """Menampilkan menu utama"""
    print("\n" + "=" * 50)
    print("    KOLEKSI GAME PYTHON - MENU UTAMA")
    print("=" * 50)
    print("1. Game Lempar Dadu (Dice Rolling Game)")
    print("2. Game Tebak Angka (Number Guessing Game)")
    print("3. Gunting Batu Kertas (Rock Paper Scissors)")
    print("4. Pembuat Kode QR (QR Code Generator)")
    print("0. Keluar")
    print("=" * 50)


def run_main_menu():
    """Fungsi utama untuk menampilkan dan menjalankan menu"""
    while True:
        display_menu()
        choice = input("Pilih game (0-4): ").strip()
        
        if choice == '1':
            play_dice_game()
        elif choice == '2':
            play_number_game()
        elif choice == '3':
            play_rock_paper_scissors()
        elif choice == '4':
            try:
                play_qr_generator()
            except ImportError:
                print("⚠️  Catatan: Library qrcode belum terinstall.")
                print("Jalankan: pip install -r requirements.txt")
        elif choice == '0':
            print("\n👋 Terima kasih sudah menggunakan aplikasi ini!")
            break
        else:
            print("⚠️  Pilihan tidak valid! Silakan masukkan 0-4")


if __name__ == "__main__":
    run_main_menu()
