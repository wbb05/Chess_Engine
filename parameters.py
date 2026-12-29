from enum import Enum

# PieceType enums
class Player(Enum):
    WHITE = 0
    BLACK = 1
    NONE = 2

class PieceType(Enum):
    PAWN = 0
    ROOK = 1
    KNIGHT = 2
    BISHOP = 3
    QUEEN = 4
    KING = 5
    NONE = 6

# Graph parameters
CANVAS_WIDTH = 500
CANVAS_HEIGHT = 500
BOARD_ROWS = 8
BOARD_COLS = 8

# Bitboard parameters
#RANK_1 = 