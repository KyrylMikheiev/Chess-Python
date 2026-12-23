from games.chess.pieces.consts import PieceType
from games.chess.pieces.pawn import Pawn
from games.chess.pieces.piece import Piece


PIECE_CLASSES: dict[PieceType, type[Piece]] = {
    PieceType.PAWN: Pawn,
    PieceType.ROOK: Pawn,
    PieceType.KNIGHT: Pawn,
    PieceType.BISHOP: Pawn,
    PieceType.QUEEN: Pawn,
    PieceType.KING: Pawn,
}