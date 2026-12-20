# Struct to hold move information
from parameters import *

class Move():
    def __init__(self, startCell: int, endCell: int, pieceType: PieceType, playerType: Player):
        self.startCell = startCell
        self.endCell = endCell
        self.pieceType = pieceType
        self.playerType = playerType