"""
Gunting Batu Kertas (Rock Paper Scissors)
Game klasik melawan komputer
"""

import random

# Konstanta agar tidak ada typo
ROCK = 'r'
SCISSORS = 's'
PAPER = 'p'

# Dictionary untuk emoji dan deskripsi
EMOJIS = {
    ROCK: '🪨',
    SCISSORS: '✂️',
    PAPER: '📄'
}

CHOICE_NAMES = {
    ROCK: 'Batu',
    SCISSORS: 'Gunting',
    PAPER: 'Kertas'
}

CHOICES = tuple(EMOJIS.keys())


def get_user_choice():
    """
    Mendapatkan pilihan dari pemain
    
    Returns:
        str: Pilihan pemain ('r', 'p', atau 's')
    
    Raises:
        ValueError: Jika pilihan tidak valid
    """
    while True:
        user_choice = input("Batu (r), Kertas (p), atau Gunting (s)? ").lower()
        if user_choice in CHOICES:
            return user_choice
        print("⚠️  Pilihan tidak valid! Gunakan r/p/s")


def get_computer_choice():
    """
    Mendapatkan pilihan random dari komputer
    
    Returns:
        str: Pilihan komputer secara random
    """
    return random.choice(CHOICES)


def determine_winner(user_choice, computer_choice):
    """
    Menentukan pemenang antara pemain dan komputer
    
    Args:
        user_choice (str): Pilihan pemain
        computer_choice (str): Pilihan komputer
    
    Returns:
        str: 'win', 'lose', atau 'draw'
    """
    if user_choice == computer_choice:
        return 'draw'
    elif (user_choice == ROCK and computer_choice == SCISSORS) or \
         (user_choice == SCISSORS and computer_choice == PAPER) or \
         (user_choice == PAPER and computer_choice == ROCK):
        return 'win'
    else:
        return 'lose'


def display_round(user_choice, computer_choice, result):
    """
    Menampilkan hasil round dengan format yang menarik
    
    Args:
        user_choice (str): Pilihan pemain
        computer_choice (str): Pilihan komputer
        result (str): Hasil ('win', 'lose', 'draw')
    """
    print(f"\nKamu memilih: {EMOJIS[user_choice]} {CHOICE_NAMES[user_choice]}")
    print(f"Komputer memilih: {EMOJIS[computer_choice]} {CHOICE_NAMES[computer_choice]}")
    
    if result == 'win':
        print("✅ Kamu Menang!")
    elif result == 'lose':
        print("❌ Kamu Kalah!")
    else:
        print("🤝 Seri!")


def play_rock_paper_scissors():
    """
    Fungsi utama untuk bermain Rock Paper Scissors
    """
    print("=" * 40)
    print("    GUNTING BATU KERTAS")
    print("=" * 40)
    
    wins = 0
    losses = 0
    draws = 0
    
    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        result = determine_winner(user_choice, computer_choice)
        
        display_round(user_choice, computer_choice, result)
        
        if result == 'win':
            wins += 1
        elif result == 'lose':
            losses += 1
        else:
            draws += 1
        
        print(f"\nSkor - Menang: {wins} | Kalah: {losses} | Seri: {draws}")
        
        play_again = input("\nMainkan lagi? (y/n): ").lower()
        if play_again != 'y':
            print("\n" + "=" * 40)
            print("STATISTIK AKHIR:")
            print(f"Total Menang: {wins}")
            print(f"Total Kalah: {losses}")
            print(f"Total Seri: {draws}")
            print("Terima kasih sudah bermain!")
            break


if __name__ == "__main__":
    play_rock_paper_scissors()
