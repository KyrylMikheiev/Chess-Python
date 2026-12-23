from games.chess.move import Move


class EnPassantMove(Move):
    def __init__(self, piece, end_square):
        super().__init__(piece, end_square)