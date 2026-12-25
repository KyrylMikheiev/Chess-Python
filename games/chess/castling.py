from games.chess.board import Board
from games.chess.castle_move import CastleMove
from games.chess.coordinates import Coordinates
from games.chess.move import Move


class Castling:

    @staticmethod
    def castle(move: CastleMove, board: Board):
        if (move.rook.moved or move.king.moved):
            raise ValueError("rook or king was moved, castling is not allowed")
        rook_coords = board.get_coords_of(move.rook)
        if move.start.x != move.end.x != rook_coords.x:
            raise ValueError("king and rook are not on the same rank")

        #if castling left -> we decrease column, otherwise increase
        castling_dir = -1 if move.start.y > move.end.y else 1

        king_move = Move(move.start, move.end, move.king)
        board.update_with(king_move)
        new_rook_coords = Coordinates(rook_coords.x, king_move.end.y - castling_dir)
        move = Move(rook_coords, new_rook_coords, move.rook)
        board.update_with(move)
