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

        self.white_king = 0x0000000000000010
        self.black_king = 0x1000000000000000

        self.current_player = Player.WHITE

    # Returns bitboard of all white pieces
    def white_pieces(self):
        return self.white_pawns | self.white_rooks | self.white_knights | self.white_bishops | self.white_queen | self.white_king

    # Returns bitboard of all black pieces
    def black_pieces(self):
        return self.black_pawns | self.black_rooks | self.black_knights | self.black_bishops | self.black_queen | self.black_king

    # Returns bitboard of all pices
    def all_pieces(self):
        return self.white_pieces() | self.black_pieces()

    # Converts state to text
    def asText(self) -> list[list[str]]:
        pieceArray = [["" for _ in range(8)] for _ in range(8)]
        mask = 0x8000000000000000
        for i in range(8):
            for j in range(8):
                # Case statement to convert piece into text
                if mask & self.white_pawns:
                    pieceArray[i][j] = "\u2659"
                elif mask & self.black_pawns:
                    pieceArray[i][j] = "\u265F"
                elif mask & self.white_rooks:
                    pieceArray[i][j] = "\u2656"
                elif mask & self.black_rooks:
                    pieceArray[i][j] = "\u265C"
                elif mask & self.white_knights:
                    pieceArray[i][j] = "\u2658"
                elif mask & self.black_knights:
                    pieceArray[i][j] = "\u265E"
                elif mask & self.white_bishops:
                    pieceArray[i][j] = "\u2657"
                elif mask & self.black_bishops:
                    pieceArray[i][j] = "\u265D"
                elif mask & self.white_queen:
                    pieceArray[i][j] = "\u2655"
                elif mask & self.black_queen:
                    pieceArray[i][j] = "\u265B"
                elif mask & self.white_king:
                    pieceArray[i][j] = "\u2654"
                elif mask & self.black_king:
                    pieceArray[i][j] = "\u265A"

                mask = mask >> 1

        return pieceArray

    # Returns piece type at a given pos
    def getPieceType(self, bitPos) -> list[Player, PieceType]:
        # Case statement to find piece at bit position
        if bitPos & self.white_pawns:
            return (Player.WHITE, PieceType.PAWN)
        elif bitPos & self.black_pawns:
            return (Player.BLACK, PieceType.PAWN)
        elif bitPos & self.white_rooks:
            return (Player.WHITE, PieceType.ROOK)
        elif bitPos & self.black_rooks:
            return (Player.BLACK, PieceType.ROOK)
        elif bitPos & self.white_knights:
            return (Player.WHITE, PieceType.KNIGHT)
        elif bitPos & self.black_knights:
            return (Player.BLACK, PieceType.KNIGHT)
        elif bitPos & self.white_bishops:
            return (Player.WHITE, PieceType.BISHOP)
        elif bitPos & self.black_bishops:
            return (Player.BLACK, PieceType.BISHOP)
        elif bitPos & self.white_queen:
            return (Player.WHITE, PieceType.QUEEN)
        elif bitPos & self.black_queen:
            return (Player.BLACK, PieceType.QUEEN)
        elif bitPos & self.white_king:
            return (Player.WHITE, PieceType.KING)
        elif bitPos & self.black_king:
            return (Player.BLACK, PieceType.KING)
        else:
            # No piece at that position
            return (Player.NONE, PieceType.NONE)

    # Moves piece from start cell to end cell
    # WARNING: Does not check for valid moves - TODO
    def move_piece(self, startBitPos, endBitPos):
        # Find type of piece at cell
        # TODO: Pass as argument?
        startPiecePlayer, startPieceType = self.getPieceType(startBitPos)
        endPiecePlayer, endPieceType = self.getPieceType(endBitPos)

        # Update correct bitboards based on piece type
        # Check for capture / block
        capture = False
        if (startPiecePlayer == Player.NONE or startPiecePlayer == endPiecePlayer):
            return # Same player, cannot move
        elif (endPiecePlayer != Player.NONE):
            # Capture move
            capture = True
            
        # Move piece in proper bitboard
        match startPiecePlayer, startPieceType:
            case Player.WHITE, PieceType.PAWN:
                self.white_pawns &= ~startBitPos # Clear piece from start
                self.white_pawns |= endBitPos    # Add piece to end
            case Player.WHITE, PieceType.ROOK:
                self.white_rooks &= ~startBitPos # Clear piece from start
                self.white_rooks |= endBitPos    # Add piece to end
            case Player.WHITE, PieceType.KNIGHT:
                self.white_knights &= ~startBitPos # Clear piece from start
                self.white_knights |= endBitPos    # Add piece to end
            case Player.WHITE, PieceType.BISHOP:
                self.white_bishops &= ~startBitPos # Clear piece from start
                self.white_bishops |= endBitPos    # Add piece to end
            case Player.WHITE, PieceType.QUEEN:
                self.white_queen &= ~startBitPos # Clear piece from start
                self.white_queen |= endBitPos    # Add piece to end
            case Player.WHITE, PieceType.KING:
                self.white_king &= ~startBitPos # Clear piece from start
                self.white_king |= endBitPos    # Add piece to end

            case Player.BLACK, PieceType.PAWN:
                self.black_pawns &= ~startBitPos # Clear piece from start
                self.black_pawns |= endBitPos    # Add piece to end
            case Player.BLACK, PieceType.ROOK:
                self.black_rooks &= ~startBitPos # Clear piece from start
                self.black_rooks |= endBitPos    # Add piece to end
            case Player.BLACK, PieceType.KNIGHT:
                self.black_knights &= ~startBitPos # Clear piece from start
                self.black_knights |= endBitPos    # Add piece to end
            case Player.BLACK, PieceType.BISHOP:
                self.black_bishops &= ~startBitPos # Clear piece from start
                self.black_bishops |= endBitPos    # Add piece to end
            case Player.BLACK, PieceType.QUEEN:
                self.black_queen &= ~startBitPos # Clear piece from start
                self.black_queen |= endBitPos    # Add piece to end
            case Player.BLACK, PieceType.KING:
                self.black_king &= ~startBitPos # Clear piece from start
                self.black_king |= endBitPos    # Add piece to end

        # Remove piece if capturing
        if (capture):
            match endPiecePlayer, endPieceType:
                case Player.WHITE, PieceType.PAWN:
                    self.white_pawns &= ~endBitPos # Clear piece from end
                case Player.WHITE, PieceType.ROOK:
                    self.white_rooks &= ~endBitPos # Clear piece from end
                case Player.WHITE, PieceType.KNIGHT:
                    self.white_knights &= ~endBitPos # Clear piece from end
                case Player.WHITE, PieceType.BISHOP:
                    self.white_bishops &= ~endBitPos # Clear piece from end
                case Player.WHITE, PieceType.QUEEN:
                    self.white_queen &= ~endBitPos # Clear piece from end
                case Player.WHITE, PieceType.KING:
                    # TODO: Signal end of game?
                    self.white_king &= ~endBitPos # Clear piece from end

                case Player.BLACK, PieceType.PAWN:
                    self.black_pawns &= ~endBitPos # Clear piece from end
                case Player.BLACK, PieceType.ROOK:
                    self.black_rooks &= ~endBitPos # Clear piece from end
                case Player.BLACK, PieceType.KNIGHT:
                    self.black_knights &= ~endBitPos # Clear piece from end
                case Player.BLACK, PieceType.BISHOP:
                    self.black_bishops &= ~endBitPos # Clear piece from end
                case Player.BLACK, PieceType.QUEEN:
                    self.black_queen &= ~endBitPos # Clear piece from end
                case Player.BLACK, PieceType.KING:
                    # TODO: Signal end of game?
                    self.black_king &= ~endBitPos # Clear piece from end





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