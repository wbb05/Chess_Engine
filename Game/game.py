# Rules for game of chess
# Inherits from MDP

from Game.mdp import MDP
from Game.state import GameState
import json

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
        pass

    # Rules for moving
    # Non-sliding pieces: Lookup tables
    # TODO: Put in seperate file?
    def white_pawn_moves(self, state: GameState):
        pass