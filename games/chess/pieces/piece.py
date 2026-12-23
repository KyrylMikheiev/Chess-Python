from games.chess.direction import Direction

from .consts import Color, PieceType


class Piece:
    def __init__(self, color: Color, char: PieceType):
        assert isinstance(color, Color), "color got wrong value"
        assert isinstance(char, PieceType), "char got wrong value"
        self.color = color
        self.char = char
        self.is_pinned = False
        self.pin_direction: Direction = None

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
            #raise ValueError("checked if the piece allowed to move because of the pin but pin direction or is_pinned flag was never set")
