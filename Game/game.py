# Rules for game of chess
# Inherits from MDP

from Game.mdp import MDP
from Game.state import GameState
from parameters import *
import json

RANK_2 = 0x000000000000FF00
RANK_3 = RANK_2 << 8
RANK_4 = RANK_3 << 8
RANK_7 = 0x00FF000000000000
RANK_6 = RANK_7 >> 8
RANK_5 = RANK_6 >> 8

class Game():
    def __init__(self):
        self.state = GameState()

        # Load tables from JSON file
        with open("non_sliding_tables.json", 'r') as file:
            self.non_sliding_tables = json.load(file)

    # MDP method
    def getState(self): # type: ignore
        return self.state

    # MDP method
    def getActions(self, state: GameState):
        # Determine player
        # Calculate moves
        pass

    # Returns board as text
    def getStateAsText(self):
        return self.state.asText()

    # Main move function
    def move_piece(self, start_row, start_col, end_row, end_col):
        # Find piece @ start_row, start_col
        # Find possible moves for that piece
        # Mask possible moves and end row, end col
        # If match, set bitboard
        # Else, return move error

        # Get bit position and find piece type
        startBitPos = 1 << (BOARD_COLS - start_row) * BOARD_ROWS - start_col - 1
        endBitPos = 1 << (BOARD_COLS - end_row) * BOARD_ROWS - end_col - 1
        # self.state.move_piece(startBitPos, endBitPos) # DEBUG

        # Rest: TODO
        piecePlayer, pieceType = self.state.getPieceType(startBitPos)

        # Generate moves using look up tables
        # Then check for match

        # Find possible moves for given pieces
        
        moves = 0 # Bitboard of moves
        match piecePlayer, pieceType:
            case Player.WHITE, PieceType.PAWN:
                moves = self.white_pawn_moves(startBitPos, self.state.all_pieces()) | self.white_pawn_attacks(startBitPos, self.state.black_pieces())
            case Player.BLACK, PieceType.PAWN:
                moves = self.black_pawn_moves(startBitPos, self.state.all_pieces()) | self.black_pawn_attacks(startBitPos, self.state.white_pieces())
            case Player.WHITE, PieceType.KNIGHT:
                moves = self.knight_moves(startBitPos) & ~self.state.white_pieces()
            case Player.BLACK, PieceType.KNIGHT:
                moves = self.knight_moves(startBitPos) & ~self.state.black_pieces()
            case Player.WHITE, PieceType.KING:
                moves = self.king_moves(startBitPos) & ~self.state.white_pieces()
            case Player.BLACK, PieceType.KING:
                moves = self.king_moves(startBitPos) & ~self.state.black_pieces()

        # Check that end_row, end_col is a valid pos
        # Update bitboards
        
        if moves & endBitPos:
            self.state.move_piece(startBitPos, endBitPos)
        # TODO: Handle errors for invalid moves

    # Rules for moving
    # Non-sliding pieces: Lookup tables
    # TODO: Put in separate file?
    # White pawn: Bitboard of pawn position
    # All pieces: Bitboard of all pieces
    def white_pawn_moves(self, white_pawn, all_pieces):
        moves = self.non_sliding_tables["white_pawns_move"][str(white_pawn)]  & ~all_pieces

        # Check for double moves where piece is blocking
        if (white_pawn & RANK_2) & (all_pieces & RANK_3):
            # Clear double move
            moves = moves & ~RANK_4
        return moves

    def white_pawn_attacks(self, white_pawn, black_pieces):
        return self.non_sliding_tables["white_pawns_attack"][str(white_pawn)] & black_pieces

    def black_pawn_moves(self, black_pawn, all_pieces):
        moves = self.non_sliding_tables["black_pawns_move"][str(black_pawn)]  & ~all_pieces
        
        # Check for double moves where piece is blocking
        if (black_pawn & RANK_7) & (all_pieces & RANK_6):
            # Clear double move
            moves = moves & ~RANK_5
        return moves

    def black_pawn_attacks(self, black_pawn, white_pieces):
        return self.non_sliding_tables["black_pawns_attack"][str(black_pawn)] & white_pieces

    def knight_moves(self, knight):
        return self.non_sliding_tables["knight_move"][str(knight)]

    def king_moves(self, king):
        return self.non_sliding_tables["king_move"][str(king)]
    