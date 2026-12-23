from __future__ import annotations


class Direction:
    def __init__(self, x: int, y: int):
        if not (-1 <= x <= 1 and -1 <= y < 1 and x != y != 0):
            raise ValueError(f"direction is not valid: ({x}, {y})")
        self.x = x
        self.y = y

    def negate(self) -> Direction:
        return Direction(self.x * -1, self.y * -1)

    def __eq__(self, value):
        if not isinstance(value, Direction):
            raise TypeError("The object is not of a type of Direction")
        return self.x == value.x and self.y == value.y