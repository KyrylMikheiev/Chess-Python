from typing import Self
from __future__ import annotations

from games.chess.direction import Direction


class Coordinates:
    def __init__(self, x: int, y: int):
        if not Coordinates.is_valid(x, y):
            raise ValueError(f"position off the board: ({x}, {y})")
        self.x = x
        self.y = y

    @staticmethod
    def is_valid(row: int, col: int) -> bool:
        return 0 <= row <= 7 and 0 <= col <= 7

    @classmethod
    def try_create(cls, x: int, y: int) -> Self | None:
        if not cls.is_valid(x, y):
            return None
        return cls(x, y)

    def moved_in_dir(self, dir: Direction) -> Coordinates | None:
        return self.try_create(self.x + dir.x, self.y + dir.y)

    def moved_in_dir_times(self, dir: Direction, times: int) -> Coordinates | None:
        return self.try_create(self.x + dir.x * times, self.y + dir.y * times)