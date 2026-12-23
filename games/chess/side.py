from constants import DEDAULT_BOARD
from games.chess.board import Board
from games.chess.castle_rights import CastleRights
from games.chess.pieces.empty_piece import Empty
from .pieces.enums import Color, PieceType
from games.chess.coordinates import Coordinates
from games.chess.move import Move


# ich frage mich ob wir überhaupt class Board brauchen und nicht die jeweiligen Positionen von Figuren auf Figuren selbst speichern
# Somit könnte man Board sparen und auch gut unterscheiden zwischen jeweilger Seite (Side)
# Man könnte auch die beiden prinzipien mit rein nehmen, aber dann verlieren wir single source of truth
# vermutlich wäre es viele bessere eine liste an figuren zu haben für jeweilige Seite
# oder wir implementieren eine methoden find_piece auf board
# brauchen wir überhaupt die liste?


class Side:

    def __init__(self, board: Board, is_white: bool, players_side: bool):
        self.board = board
        self.color = Color.WHITE if is_white else Color.BLACK
        self.pawn_row = 6 if players_side else 1
        self.castle_rights = CastleRights()

    # def place_pieces(self):
    #     for i in range(8):
    #         for j in range(8):
    #             piece_type = DEDAULT_BOARD[i][j]
    #             # make sure each init method from dictionary only needs color (empty piece e.g doesnt need anything)
    #             if piece_type != PieceType.EMPTY:
    #                 piece = PIECE_CLASSES[piece_type](self.color)
    #             else:
    #                 piece = Empty()
    #             self.board.set_piece(Coordinates(i, j), piece)

    def get_all_possible_moves(self, board: Board) -> list[Move]:
        moves: list[Move] = []
        for i in range(8):
            for j in range(8):
                pos = Coordinates(i, j)
                piece = board.get_piece(pos)
                if not piece.compare_with(Empty()) and piece.get_color() == self.color:
                    # we could calculate pos for each piece, but it requires a double for loop again
                    # for efficiency purpouses we calculate it once here and give it out
                    piece.put_moves(board, pos, moves)
        return moves
