from games.chess.coordinates import Coordinates
from games.chess.pieces.piece import Piece


class Move:
    def __init__(self, start: Coordinates, end: Coordinates, piece: Piece):
        self.start = start
        self.end = end
        self.piece = piece