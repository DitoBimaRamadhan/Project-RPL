# -*- coding: utf-8 -*-
"""
Project Configuration File
"""

# Project Metadata
PROJECT_NAME = "Koleksi Game Python"
PROJECT_VERSION = "1.0.0"
PROJECT_AUTHOR = "Tim RPL"
PROJECT_DESCRIPTION = "Koleksi game mini Python untuk pembelajaran"

# Game List
GAMES = {
    "1": {
        "name": "Game Lempar Dadu",
        "english_name": "Dice Rolling Game",
        "module": "src.dice_game",
        "function": "play_dice_game",
        "emoji": "🎲"
    },
    "2": {
        "name": "Game Tebak Angka",
        "english_name": "Number Guessing Game",
        "module": "src.number_game",
        "function": "play_number_game",
        "emoji": "🎯"
    },
    "3": {
        "name": "Gunting Batu Kertas",
        "english_name": "Rock Paper Scissors",
        "module": "src.rock_paper_scissors",
        "function": "play_rock_paper_scissors",
        "emoji": "✂️"
    },
    "4": {
        "name": "Pembuat Kode QR",
        "english_name": "QR Code Generator",
        "module": "src.qr_generator",
        "function": "play_qr_generator",
        "emoji": "📱"
    }
}

# Configuration
DEBUG = False
LANGUAGE = "ID"  # ID untuk Indonesia, EN untuk English

# Game settings
DICE_MIN = 1
DICE_MAX = 6
NUMBER_GAME_MIN = 1
NUMBER_GAME_MAX = 100

# QR Code settings
QR_OUTPUT_DIR = "qr_codes"
QR_DEFAULT_FILENAME = "qrcode.png"
QR_BOX_SIZE = 10
QR_BORDER = 4

# UI Settings
SEPARATOR_LENGTH = 40
USE_EMOJI = True
