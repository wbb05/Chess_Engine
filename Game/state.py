# Class for a game state
# Set of bitboards for each piece and player
# TODO: Right now just pawns

# Board:
# 63 62 61 60 59 58 57 56
# 55 ...
# ...
# 7 6 5 4 3 2 1 0

from parameters import *

class GameState:
    def __init__(self):
        self.white_pawns = 0x000000000000FF00
        self.black_pawns = 0x00FF000000000000
        # TODO
        self.white_rooks = 0x0000000000000081
        self.black_rooks = 0x8100000000000000

        self.white_knights = 0x0000000000000042
        self.black_knights = 0x4200000000000000

        self.white_bishops = 0x0000000000000024
        self.black_bishops = 0x2400000000000000

        self.white_queen = 0x0000000000000008
        self.black_queen = 0x0800000000000000

        self.white_king = 0x000000000000010
        self.black_king = 0x100000000000000

        self.current_player = Player.WHITE

    # Converts state to text
    def asText(self):
        pieceArray = [["" for _ in range(7)] for _ in range(7)]
        mask = 0x8000000000000000
        for i in range(7):
            for j in range(7):
                # Case statement to convert piece into text
                if mask & self.white_pawns:
                    pieceArray[i][j] = "\u2659"
                elif mask & self.balck_pawns:
                    pieceArray[i][j] = "\u265F"
                elif mask & self.


                mask = mask >> 1



    # Prints a given bitboard
    @staticmethod
    def print_state(bitboard):
        FILE_H = 0x0101010101010101
        cell = 1 << 63
        while cell:
            if bitboard & cell:
                print("1", end= " ")
            else:
                print("0", end=" ")

            if cell & FILE_H:
                print()

            cell = cell >> 1