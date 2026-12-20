# Class to handle user inputs
from GUI.main_window import MainWindow
from Game.game import Game

class Controller():
    def __init__(self, model: Game, view: MainWindow):
        self.model = model
        self.view = view

        # Display
        self.view.clear()
        # TODO: Use draw board


    