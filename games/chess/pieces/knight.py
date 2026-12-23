from games.chess.coordinates import Coordinates
from games.chess.direction import Direction
from games.chess.move import Move
from games.chess.pieces.enums import PieceType
from games.chess.pieces.piece import Piece
from games.chess.board import Board

class Knight(Piece):
    def __init__(self, color):
        move_dirs: list[Direction] = [(-2, +1), (-1, +2), (+1, +2), (+2, +1), (-2, -1), (-1, -2), (+1, -2), (+2, -1)]
        super().__init__(color, PieceType.KNIGHT, move_dirs)

    def put_moves(self, board: Board, pos: Coordinates, moves: list[Move]) -> None:
        self.put_moves_for_slidable_piece(board, pos, moves)