from games.chess.coordinates import Coordinates
from games.chess.move import Move
from games.chess.pieces.empty_piece import Empty
from games.chess.pieces.piece import Piece
from games.chess.pieces.pawn import Pawn

class Board:
    def __init__(self, is_player_white: bool):
        self.board: list[list[Piece]] = []
        for i in range(8):
            self.board.append([])
            for j in range(8):
                self.board[i].append(Empty())

    def set_piece(self, pos: Coordinates, piece: Piece):
        self.board[pos.x][pos.y] = piece

    def get_piece(self, pos: Coordinates) -> Piece:
        return self.board[pos.x][pos.y]

    def get_coords_of(self, piece: Piece) -> Coordinates:
        for i in range(8):
            for j in range(8):
                #using try_create is probably better approach
                # but as we go trough fixed size board
                # we may use this constructor instead of it
                coords = Coordinates(i, j)
                if self.get_piece(coords).compare_with(piece):
                    return coords

    def compare_pieces_on_squares(self, square1: Coordinates, square2: Coordinates) -> bool:
        return self.get_piece(square1).compare_with(self.get_piece(square2))

    def is_square_empty(self, square: Coordinates) -> bool:
        return self.get_piece(square).compare_with(Empty())

    def print(self):
        for i in range(8):
            for j in range(8):
                self.board[i][j].print()
            print()

    def setup_pawns(self):
        for i in range(8):
            pos = Coordinates(self.pawn_row, i)
            pawn = Pawn(self.color)
            self.set_piece(pos, pawn)

    def update_with(self, move: Move):
        self.set_piece(move.start, Empty())
        self.set_piece(move.end, move.piece)