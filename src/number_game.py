"""
Game Tebak Angka (Number Guessing Game)
Game untuk menebak angka acak antara 1-100
"""

import random


def generate_random_number(min_num=1, max_num=100):
    """
    Menghasilkan angka acak dalam rentang tertentu
    
    Args:
        min_num (int): Batas bawah rentang (default: 1)
        max_num (int): Batas atas rentang (default: 100)
    
    Returns:
        int: Angka acak dalam rentang
    """
    return random.randint(min_num, max_num)


def give_hint(guess, number_to_guess):
    """
    Memberikan petunjuk tentang tebakan
    
    Args:
        guess (int): Tebakan dari pemain
        number_to_guess (int): Angka yang harus ditebak
    
    Returns:
        str: Petunjuk apakah terlalu tinggi atau terlalu rendah
    """
    if guess < number_to_guess:
        return "Terlalu rendah! Coba yang lebih besar."
    elif guess > number_to_guess:
        return "Terlalu tinggi! Coba yang lebih kecil."
    else:
        return "Benar!"


def play_number_game():
    """
    Fungsi utama untuk bermain game tebak angka
    """
    print("=" * 40)
    print("    GAME TEBAK ANGKA")
    print("=" * 40)
    print("Tebak angka antara 1 dan 100!")
    
    while True:
        number_to_guess = generate_random_number(1, 100)
        attempts = 0
        
        while True:
            try:
                guess = int(input("\nMasukkan tebakan Anda: "))
                
                if guess < 1 or guess > 100:
                    print("Angka harus berada antara 1 dan 100!")
                    continue
                
                attempts += 1
                hint = give_hint(guess, number_to_guess)
                print(hint)
                
                if guess == number_to_guess:
                    print(f"🎉 Selamat! Tebakanmu benar dalam {attempts} percobaan!")
                    break
                    
            except ValueError:
                print("⚠️  Masukkan angka yang valid!")
        
        play_again = input("\nMainkan lagi? (y/n): ").lower()
        if play_again != 'y':
            print("Terima kasih sudah bermain!")
            break


if __name__ == "__main__":
    play_number_game()
