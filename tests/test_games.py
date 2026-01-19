"""
Unit tests untuk semua module game
"""

import unittest
from src.dice_game import roll_dice, display_result
from src.number_game import generate_random_number, give_hint
from src.rock_paper_scissors import (
    get_computer_choice, determine_winner, CHOICES, ROCK, SCISSORS, PAPER
)


class TestDiceGame(unittest.TestCase):
    """Test cases untuk Dice Game"""
    
    def test_roll_dice_returns_tuple(self):
        """Test bahwa roll_dice mengembalikan tuple"""
        result = roll_dice()
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)
    
    def test_roll_dice_values_in_range(self):
        """Test bahwa nilai dadu berada dalam range 1-6"""
        for _ in range(100):  # Test multiple times
            die1, die2 = roll_dice()
            self.assertGreaterEqual(die1, 1)
            self.assertLessEqual(die1, 6)
            self.assertGreaterEqual(die2, 1)
            self.assertLessEqual(die2, 6)


class TestNumberGame(unittest.TestCase):
    """Test cases untuk Number Guessing Game"""
    
    def test_generate_random_number_default(self):
        """Test generate angka dengan parameter default (1-100)"""
        for _ in range(50):
            num = generate_random_number()
            self.assertGreaterEqual(num, 1)
            self.assertLessEqual(num, 100)
    
    def test_generate_random_number_custom_range(self):
        """Test generate angka dengan custom range"""
        for _ in range(50):
            num = generate_random_number(10, 20)
            self.assertGreaterEqual(num, 10)
            self.assertLessEqual(num, 20)
    
    def test_give_hint_too_low(self):
        """Test hint ketika tebakan terlalu rendah"""
        hint = give_hint(30, 50)
        self.assertIn("rendah", hint.lower())
    
    def test_give_hint_too_high(self):
        """Test hint ketika tebakan terlalu tinggi"""
        hint = give_hint(70, 50)
        self.assertIn("tinggi", hint.lower())
    
    def test_give_hint_correct(self):
        """Test hint ketika tebakan benar"""
        hint = give_hint(50, 50)
        self.assertIn("benar", hint.lower())


class TestRockPaperScissors(unittest.TestCase):
    """Test cases untuk Rock Paper Scissors Game"""
    
    def test_computer_choice_valid(self):
        """Test bahwa komputer memilih dari pilihan yang valid"""
        for _ in range(50):
            choice = get_computer_choice()
            self.assertIn(choice, CHOICES)
    
    def test_determine_winner_draw(self):
        """Test ketika seri"""
        result = determine_winner(ROCK, ROCK)
        self.assertEqual(result, 'draw')
    
    def test_determine_winner_player_wins(self):
        """Test ketika pemain menang"""
        # Batu mengalahkan Gunting
        result = determine_winner(ROCK, SCISSORS)
        self.assertEqual(result, 'win')
        
        # Gunting mengalahkan Kertas
        result = determine_winner(SCISSORS, PAPER)
        self.assertEqual(result, 'win')
        
        # Kertas mengalahkan Batu
        result = determine_winner(PAPER, ROCK)
        self.assertEqual(result, 'win')
    
    def test_determine_winner_player_loses(self):
        """Test ketika pemain kalah"""
        # Gunting kalah dari Batu
        result = determine_winner(SCISSORS, ROCK)
        self.assertEqual(result, 'lose')
        
        # Kertas kalah dari Gunting
        result = determine_winner(PAPER, SCISSORS)
        self.assertEqual(result, 'lose')
        
        # Batu kalah dari Kertas
        result = determine_winner(ROCK, PAPER)
        self.assertEqual(result, 'lose')


if __name__ == '__main__':
    unittest.main()
