"""
Constants for the Chess game
"""
import pygame as p

# Window dimensions
WIDTH = HEIGHT = 750
DIMENSION = 8  # Board size (8x8)
BAR_HEIGHT = 50  # Control bar height
BOARD_SIZE = HEIGHT - BAR_HEIGHT  # Board size (excluding control bar)
SQ_SIZE = BOARD_SIZE // DIMENSION  # Size of each square on the board
MAX_FPS = 15  # Maximum frame rate

# Colors
WHITE = p.Color("white")
BLACK = p.Color("black")
GRAY = p.Color("gray")
BLUE = p.Color("blue")
YELLOW = p.Color("yellow")

# Board colors
BOARD_COLORS = [WHITE, GRAY]

# Font settings
FONT_NAME = "Helvetica"
FONT_SIZE_LARGE = 50
FONT_SIZE_MEDIUM = 45
FONT_SIZE_SMALL = 24

# Piece types
PIECE_TYPES = ['wp', 'wR', 'wN', 'wB', 'wQ', 'wK', 'bp', 'bR', 'bN', 'bB', 'bQ', 'bK']

# Asset paths
ASSETS_DIR = "./assets"
IMAGES_DIR = f"{ASSETS_DIR}/imgs-80px"
BACKGROUNDS_DIR = f"{ASSETS_DIR}/backgrounds"
SOUNDS_DIR = f"{ASSETS_DIR}/sounds"

# Background image
BACKGROUND_IMAGE = f"{BACKGROUNDS_DIR}/back3.png"

# Sound files
MOVE_SOUND = f"{SOUNDS_DIR}/move.wav"
CAPTURE_SOUND = f"{SOUNDS_DIR}/capture.wav"

