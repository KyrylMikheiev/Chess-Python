from games.chess.move import Move
from games.chess.coordinates import Coordinates
from games.chess.pieces.king import King
from games.chess.pieces.rook import Rook

class CastleMove(Move):
    def __init__(self, start: Coordinates, end: Coordinates, king: King, rook: Rook):
        # TODO: storing king twice
        # i dont like the way we handle it here
        super().__init__(start, end, king)
        self.king = king
        self.rook = rook