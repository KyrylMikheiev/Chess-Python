from __future__ import annotations


from constants import PIECE_DIRECTIONS
from games.chess.board import Board
from games.chess.coordinates import Coordinates
from games.chess.direction import Direction
from abc import ABC, abstractmethod

from games.chess.move import Move
from games.chess.pieces.empty_piece import Empty

from .enums import Color, PieceType


class Piece(ABC):
    def __init__(self, color: Color, char: PieceType, move_dirs: list[Direction]):
        assert isinstance(color, Color), "color got wrong value"
        assert isinstance(char, PieceType), "char got wrong value"
        self.color = color
        self.char = char
        self.is_pinned = False
        self.pin_direction: Direction = None
        self.move_dirs = move_dirs

    def compare_with(self, piece: Piece) -> bool:
        return self.char == piece.char

    def compare_colors_with(self, piece: Piece) -> bool:
        return self.color == piece.color

    def get_color(self) -> Color:
        return self.color

    def print(self):
        print(f'{self.color.value}{self.char.value}', end=" ")

    def set_pin(self, direction: Direction):
        self.is_pinned = True
        self.pin_direction = direction

    def unset_pin(self):
        self.is_pinned = False

    def allowed_to_move_in_dir(self, direction: Direction):
        if not isinstance(direction, Direction):
            raise TypeError("given direction is not of a type of direction")
        if self.is_pinned == False or \
                direction == self.pin_direction or \
                direction == self.pin_direction.negate():
            return True
            #raise ValueError("checked if the piece allowed to move because of the pin
            # but pin direction or is_pinned flag was never set")

    @abstractmethod
    def put_moves(self, board: Board, pos: Coordinates, moves: list[Move]) -> None:
        return None

    def put_moves_for_slidable_piece(self, board: Board, pos: Coordinates, moves: list[Move]):
        for dx, dy in self.move_dirs:
            r, c = pos.x, pos.y #set start value
            while True:
                r += dx
                c += dy
                target_coord = Coordinates.try_create(r, c)
                if target_coord is None:
                    break
                if not self.allowed_to_move_in_dir(Direction(dx, dy)):
                    break

                target = board.get_piece(target_coord)
                if target.compare_with(Empty()):
                    moves.append(Move(pos, target_coord, self))
                #capture
                elif not target.compare_colors_with(self):
                    moves.append(Move(pos, target_coord, self))
                    # you cannot move further because of the enemy piece, thats why break
                    break
                else:
                    # blocked by same color
                    break