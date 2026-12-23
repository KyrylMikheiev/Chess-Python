from enum import Enum

class Color(Enum):
    EMPTY = "-"
    WHITE = "w"
    BLACK = "b"

class PieceType(Enum):
    EMPTY   = "-"
    PAWN    = "p"
    ROOK    = "r"
    KNIGHT  = "n"
    BISHOP  = "b"
    QUEEN   = "q"
    KING    = "k"