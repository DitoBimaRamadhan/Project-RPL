"""
Game Lempar Dadu (Dice Rolling Game)
Game sederhana untuk melempar 2 dadu
"""

import random


def roll_dice():
    """
    Melempar 2 dadu dan mengembalikan hasilnya
    
    Returns:
        tuple: Tuple berisi dua nilai (1-6) untuk setiap dadu
    """
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    return die1, die2


def display_result(die1, die2):
    """
    Menampilkan hasil lemparan dadu dengan format yang menarik
    
    Args:
        die1 (int): Nilai dadu pertama
        die2 (int): Nilai dadu kedua
    """
    total = die1 + die2
    print(f"Dadu 1: {die1} | Dadu 2: {die2}")
    print(f"Total: {total}")
    return total


def play_dice_game():
    """
    Fungsi utama untuk bermain game lempar dadu
    """
    print("=" * 40)
    print("    GAME LEMPAR DADU (DICE ROLLING)")
    print("=" * 40)
    
    while True:
        choice = input("\nLempar dadu? (y/n): ").lower()
        if choice == 'y':
            die1, die2 = roll_dice()
            display_result(die1, die2)
        elif choice == 'n':
            print("Terima kasih sudah bermain!")
            break
        else:
            print("Pilihan tidak valid! Silakan masukkan 'y' atau 'n'")


if __name__ == "__main__":
    play_dice_game()
