# Class to handle user inputs
from GUI.main_window import MainWindow
from Game.game import Game
from parameters import *
from math import floor

class Controller():
    def __init__(self, model: Game, view: MainWindow):
        self.model = model
        self.view = view

        # Display
        # TODO: Use draw board
        pieces = self.model.getStateAsText()
        self.view.clear_board()
        self.view.draw_board(pieces)

        # Bind button click on canvas to selected in region
        # TODO: Get canvas from view like this?
        canvas = self.view.get_canvas()
        canvas.bind("<ButtonPress-1>", self.cell_selected)

        # Start FSM
        self.init_player_fsm()

    # Starts game FSM, where players take turns
    def init_player_fsm(self):
        self.is_piece_selected = False # Whether player is actively moving a piece
        self.piece_selected_pos = (0,0) # Selected piece

    def cell_selected(self, event):

        # Find piece (give to model)
        # Model holds current piece
    

        # Find text (piece) location from event location
        offset = CANVAS_WIDTH / BOARD_COLS
        text_x = floor(event.x / offset) * (offset) + offset/2
        text_y = floor(event.y / offset) * (offset) + offset/2

        # TODO: Find piece row, col
        row = floor(event.y / offset)
        col = floor(event.x / offset)

        # Call FSM to determine next move
        self.player_move(row, col)


    # Determines what to do when a piece is selected
    # row, col: Piece row, col
    def player_move(self, row, col):
        # Find text at location
        #text_id, player = self.canvas_text[(x, y)]

        # If piece chosen, move to selected position if empty
        if self.is_piece_selected and (row,col) != self.piece_selected_pos:

            # Move piece
            # TODO: Make function move_piece(start_row, start_col, end_row, end_col)
            start_row, start_col = self.piece_selected_pos
            self.model.move_piece(start_row, start_col, row, col)

            # Display new board
            pieces = self.model.getStateAsText()
            self.view.clear_board()
            self.view.draw_board(pieces)

            # Reset for next move
            self.is_piece_selected = False

        # If piece chosen but selected to same position, don't move and deselect
        elif self.is_piece_selected and (row,col) == self.piece_selected_pos:
            self.is_piece_selected = False

            # Redraw board
            pieces = self.model.getStateAsText()
            self.view.clear_board()
            self.view.draw_board(pieces)

        # Else if not actively moving, choose selected piece
        elif not self.is_piece_selected: # and player != Player.NONE:
            self.piece_selected_pos = (row, col)
            self.is_piece_selected = True

            # Visually select piece
            pieceFill = {(row,col): "lightblue"}
            pieces = self.model.getStateAsText()
            self.view.clear_board()
            self.view.draw_board(pieces, pieceFill)
        
        # Else, invalid move, no action taken
            


        