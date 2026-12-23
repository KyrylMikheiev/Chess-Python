from games.chess.coordinates import Coordinates
from games.chess.direction import Direction
from games.chess.move import Move
from games.chess.pieces.enums import PieceType
from games.chess.pieces.piece import Piece
from games.chess.board import Board

class Queen(Piece):
    def __init__(self, color):
        move_dirs: list[Direction] = [(+1, +1), (+1, -1), (-1, -1), (-1, +1), (+1, 0), (0, +1), (-1, 0), (0, -1)]
        super().__init__(color, PieceType.QUEEN, move_dirs)

    def put_moves(self, board: Board, pos: Coordinates, moves: list[Move]) -> None:
        self.put_moves_for_slidable_piece(board, pos, moves)