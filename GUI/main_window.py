# Used to layout and describe main window
# Also used to handle events from widgets, etc.
from tkinter import *
from tkinter import ttk
from math import floor
from enum import Enum
from  parameters import *
    

class MainWindow:
    def __init__(self, root: Tk):
        # Main window
        root.title("Chess")
        root.geometry("500x500")
        root.rowconfigure(0, weight= 1)
        root.columnconfigure(0, weight = 1)

        mainframe = ttk.Frame(root, padding=(3, 3, 12, 12))
        mainframe.grid(column=0, row=0, sticky=(N, W, E, S))

        # Mainframe layout
        mainframe.rowconfigure(0, weight= 1)
        mainframe.columnconfigure(0, weight=1)

        # Create chessboard
        self.init_canvas(mainframe)

    # Creates chessboard
    def init_canvas(self, mainframe):
        # Chess table
        # Canvas
        self.canvas = Canvas(mainframe, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.grid(column= 0, row = 0, columnspan= BOARD_COLS, sticky = (N, W, E, S))
        self.canvas_text = {}

    # Draws checkerboard and pieces
    # Pieces: 2D array of UTF values
    # pieceFill: Possible fill color for pieces (i.e. selected piece)
    def draw_board(self, pieces, pieceFill = None):
        color_square = False
        offset = CANVAS_WIDTH / BOARD_COLS / 2 # Should be same for rows and cols
        x = offset
        y = offset
        for row_i,row in enumerate(pieces):
            for col, piece in enumerate(row):
                # Color square
                if not color_square: self.canvas.create_rectangle(x - offset, y - offset, x + offset, y + offset, fill= "green")
                color_square = not color_square

                # Place chess piece
                # Also store text id and type of piece
                text_id = self.canvas.create_text(x, y, text= piece, font= ("Arial", 30))
                if pieceFill != None and (row_i, col) in pieceFill:
                    self.canvas.itemconfigure(text_id, fill=pieceFill[(row_i,col)]) 

                if row_i < 2: player = Player.BLACK
                elif row_i > 5: player = Player.WHITE
                else: player = Player.NONE
                self.canvas_text[(x,y)] = (text_id, player)

                x += CANVAS_WIDTH / BOARD_COLS
                
            y += CANVAS_HEIGHT / BOARD_ROWS
            x = offset
            color_square = not color_square

    # Clears board
    # TODO: Optimization - Don't erase checkerboard?
    def clear_board(self):
        self.canvas.delete("all")

    # Returns canvas object
    def get_canvas(self) -> Canvas:
        return self.canvas

        
        

        