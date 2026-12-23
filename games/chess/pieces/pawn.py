from __future__ import annotations


from games.chess.board import Board
from games.chess.coordinates import Coordinates
from games.chess.direction import Direction
from games.chess.move import Move
from games.chess.pieces.empty_piece import Empty

from .enums import Color, PieceType
from games.chess.pieces.piece import Piece

class PawnMoveDirection:
    def __init__(self, dir: int):
        assert dir == 1 or dir == -1, f"pawn move direction is wrong. Needs to be either 1 or -1, got {dir}"
        self.value = dir

class Pawn(Piece):
    def __init__(self, color: Color, move_dir: PawnMoveDirection):
        super().__init__(color, PieceType.PAWN, list(Direction(move_dir.value, 0)))
        self.move_dir = self.move_dirs[0].x
        self.moved = False

        """
        there are 4 possible next squares and there are 3 basic rules:
        - single/double move ahead
        - capture left/right (enemy piece is diagonally)
        - en passant left/right
            - (enemy piece is a pawn, which moved two squares
            and is on the left/right side of the current pawn)

        capturing left/right and doing en passent result same end square.
        With that said: single move, double move, capture/en passant right, capture/en passant left (4 possible squares)
    """
    def get_moves(self, board: Board, pos: Coordinates, moves: list[Move]):
        if not isinstance(self, Pawn):
            raise ValueError("provided piece is not a pawn.")
        for i in range(1, 3):
            dir = Direction(0, self.move_dir)
            if self.allowed_to_move_in_dir(dir):
                break
            next_square = pos.moved_in_dir_times(dir, i)
            # None means out of bounds
            if next_square is None:
                break
            piece_ahead = board.get_piece(next_square)
            if isinstance(piece_ahead, Empty):
                if i == 2 and not self.moved:
                    moves.append(Move(pos, next_square, self))

        #capture on the left
        self.check_captures_with_pawn(self, board, pos, moves, 1)
        #capture on the right
        self.check_captures_with_pawn(self, board, pos, moves, -1)

    def check_captures_with_pawn(self, board: Board, pawn: Pawn, pos: Coordinates, moves: list[Move], neg: int):
        # capture on the left
        dir = Direction(self.move_dir, self.move_dir * neg)
        diagonal_square = pos.moved_in_dir(dir)
        if diagonal_square is not None and pawn.allowed_to_move_in_dir(dir):
            piece_diagonally = board.get_piece(diagonal_square)
            if not isinstance(piece_diagonally, Empty):
                moves.append(Move(pos, diagonal_square, pawn))
            # if left diagonal square is available, then right/left square must be availbaly as well.
            # that is why we may construct it directly this time
            next_square = Coordinates(pos.x, pos.y + self.move_dir * neg)
            piece_on_next_square = board.get_piece(next_square)
            #TODO: "and enpassant is allowed"
            if isinstance(piece_on_next_square, Pawn):
                moves.append(Move(pos, next_square, pawn))

