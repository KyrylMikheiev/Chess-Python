from games.chess.coordinates import Coordinates
from games.chess.pieces.consts import Color, PieceType
from games.chess.pieces.empty_piece import Empty
from games.chess.pieces.piece import Piece
from games.chess.pieces.pawn import Pawn
from constants import DEDAULT_BOARD
from games.chess.pieces.piece_type_to_class_map import PIECE_CLASSES


class Board:
    def __init__(self, is_player_white: bool):
        self.board: list[list[Piece]] = []
        for i in range(8):
            self.board.append([])
            for j in range(8):
                self.board[i].append(Empty())

    def set_piece(self, pos: Coordinates, piece: Piece):
        self.board[pos.x][pos.y] = piece

    def get_piece(self, pos: Coordinates) -> Piece:
        return self.board[pos.x][pos.y]

    def compare_pieces(self, piece1: Piece, piece2: Piece) -> bool:
        return piece1.char == piece2.char

    def compare_pieces_on_squares(self, square1: Coordinates, square2: Coordinates) -> bool:
        return self.get_piece(square1).char == self.get_piece(square2).char

    def is_empty_square(self, square: Coordinates) -> bool:
        return self.compare_pieces(self.get_piece(square), Empty())

    def print(self):
        for i in range(8):
            for j in range(8):
                self.board[i][j].print()
            print()

    def setup_pawns(self):
        for i in range(8):
            pos = Coordinates(self.pawn_row, i)
            pawn = Pawn(self.color)
            self.set_piece(pos, pawn)