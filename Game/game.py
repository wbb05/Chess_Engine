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
        self.state.move_piece(startBitPos, endBitPos) # DEBUG

        # Rest: TODO
        piecePlayer, pieceType = self.state.getPieceType(startBitPos)

        # Generate moves using look up tables
        # Then check for match

        # Find possible moves for given pieces
        
        moves = 0 # Bitboard of moves
        match piecePlayer, pieceType:
            case Player.WHITE, PieceType.PAWN:
                #moves = self.white_pawn_moves(startBitPos, self.state.all_pieces())
                pass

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
        moves = self.non_sliding_tables["white_pawns_move"][white_pawn]  & ~all_pieces

        # Check for double moves where piece is blocking
        if (white_pawn & RANK_2) & (all_pieces & RANK_3):
            # Clear double move
            moves = moves & ~RANK_4
        return moves

    def white_pawn_attacks(self, state: GameState):
        return self.non_sliding_tables["white_pawns_attack"][state.white_pawns] & state.black_pieces()

    def black_pawn_moves(self, state: GameState):
        moves = self.non_sliding_tables["black_pawns_move"][state.black_pawns]  & ~state.all_pieces()
        
        # Check for double moves where piece is blocking
        if (state.black_pawns & RANK_7) & (state.all_pieces() & RANK_6):
            # Clear double move
            moves = moves & ~RANK_5
        return moves

    def black_pawn_attacks(self, state: GameState):
        return self.non_sliding_tables["black_pawns_attack"][state.black_pawns] & state.white_pieces()
    