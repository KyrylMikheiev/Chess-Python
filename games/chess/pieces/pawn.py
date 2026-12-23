from .consts import Color, PieceType
from games.chess.pieces.piece import Piece


class Pawn(Piece):
    def __init__(self, color: Color):
        super().__init__(color, PieceType.PAWN)
        self.moved = False