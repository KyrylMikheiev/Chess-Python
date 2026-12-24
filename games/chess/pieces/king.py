from games.chess.coordinates import Coordinates
from games.chess.direction import Direction
from games.chess.move import Move
from games.chess.pieces.enums import PieceType
from games.chess.pieces.piece import Piece
from games.chess.pieces.empty_piece import Empty
from games.chess.board import Board

class King(Piece):
    def __init__(self, color):
        move_dirs: list[Direction] = [(+1, +1), (+1, -1), (-1, -1), (-1, +1), (+1, 0), (0, +1), (-1, 0), (0, -1)]
        super().__init__(color, PieceType.KING, move_dirs)
        self.moved = False

    #TODO: logic with knight moves is similar -> put into one method?
    def put_moves(self, board: Board, pos: Coordinates, moves: list[Move]) -> None:
        for dx, dy in self.move_dirs:
            target_coord = Coordinates.try_create(pos.x + dx, pos.y + dy)
            #TODO: is pinned is not allowed per se, need to remove it and probably change with check
            if target_coord is not None and not self.is_pinned:
                target = board.get_piece(target_coord)
                if target.compare_with(Empty()) or not target.compare_colors_with(self):
                    moves.append(Move(pos, target_coord, self))
