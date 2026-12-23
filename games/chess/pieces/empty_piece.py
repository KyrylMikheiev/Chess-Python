from .consts import Color, PieceType
from games.chess.pieces.piece import Piece


class Empty(Piece):
    def __init__(self):
        super().__init__(Color.EMPTY, PieceType.EMPTY)