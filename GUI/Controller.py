# Class to handle user inputs
from GUI.main_window import MainWindow
from Game.game import Game

class Controller():
    def __init__(self, model: Game, view: MainWindow):
        self.model = model
        self.view = view

        # Display
        # TODO: Use draw board
        pieces = self.model.getStateAsText()
        self.view.clear_board()
        self.view.draw_board(pieces)