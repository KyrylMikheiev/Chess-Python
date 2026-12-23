from .enums import Color, PieceType
from games.chess.pieces.piece import Piece
from games.chess.direction import Direction


class Empty(Piece):
    def __init__(self):
        super().__init__(Color.EMPTY, PieceType.EMPTY, list(Direction(0, 0)))

    def put_moves(self, board, pos, moves):
        return None