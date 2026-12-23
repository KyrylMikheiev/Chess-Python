from games.chess.move import Move


class CastleMove(Move):
    def __init__(self, piece, end_square):
        super().__init__(piece, end_square)