from constants import DEDAULT_BOARD
from games.chess.board import Board
from games.chess.castle_rights import CastleRights
from games.chess.direction import Direction
from games.chess.pieces.empty_piece import Empty
from games.chess.pieces.pawn import Pawn
from games.chess.pieces.piece_type_to_class_map import PIECE_CLASSES
from .consts import Color, PieceType
from games.chess.coordinates import Coordinates
from games.chess.move import Move


class Side:

    def __init__(self, board: Board, is_white: bool, players_side: bool):
        self.board = board
        self.color = Color.WHITE if is_white else Color.BLACK
        self.pawn_dir = -1 if players_side else 1
        self.pawn_row = 6 if players_side else 1
        self.castle_rights = CastleRights()
        self.move_functions: dict[PieceType, function] = {
                        PieceType.PAWN: self.get_pawn_moves,
                        PieceType.ROOK: self.get_rook_moves,
                        PieceType.KNIGHT: self.get_knight_moves,
                        PieceType.BISHOP: self.get_bishop_moves,
                        PieceType.QUEEN: self.get_queen_moves,
                        PieceType.KING: self.get_king_moves
                        }

    def place_pieces(self):
        for i in range(8):
            for j in range(8):
                piece_type = DEDAULT_BOARD[i][j]
                # make sure each init method from dictionary only needs color (empty piece e.g doesnt need anything)
                if piece_type != PieceType.EMPTY:
                    piece = PIECE_CLASSES[piece_type](self.color)
                else:
                    piece = Empty()
                self.board.set_piece(Coordinates(i, j), piece)

    def get_all_possible_moves(self, board: Board) -> list[Move]:
        moves: list[Move] = []
        for i in range(8):
            for j in range(8):
                pos = Coordinates(i, j)
                piece = board.get_piece(pos)
                if piece.char != PieceType.EMPTY and piece.color == self.color:
                    self.move_functions[piece.char](pos, moves)
        return moves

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
    def get_pawn_moves(self, pos: Coordinates, moves: list[Move]):
        pawn = self.board.get_piece(pos)
        assert isinstance(pawn, Pawn), "piece is not a pawn"
        for i in range(1, 3):
            dir = Direction(0, self.pawn_dir)
            if pawn.allowed_to_move_in_dir(dir):
                break
            next_square = pos.moved_in_dir_times(dir, i)
            # None means out of bounds
            if next_square is None:
                break
            piece_ahead = self.board.get_piece(next_square)
            if isinstance(piece_ahead, Empty):
                if i == 2 and not pawn.moved:
                    moves.append(Move(pos, next_square, pawn))

        #capture on the left
        self.check_captures_with_pawn(pawn, pos, moves, 1)
        #capture on the right
        self.check_captures_with_pawn(pawn, pos, moves, -1)

    def check_captures_with_pawn(self, pawn: Pawn, pos: Coordinates, moves: list[Move], neg: int):
        # capture on the left
        dir = Direction(self.pawn_dir, self.pawn_dir * neg)
        diagonal_square = pos.moved_in_dir(dir)
        if diagonal_square is not None and pawn.allowed_to_move_in_dir(dir):
            piece_diagonally = self.board.get_piece(diagonal_square)
            if not isinstance(piece_diagonally, Empty):
                moves.append(Move(pos, diagonal_square, pawn))
            # if left diagonal square is available, then right/left square must be availbaly as well.
            # that is why we may construct it directly this time
            next_square = Coordinates(pos.x, pos.y + self.pawn_dir * neg)
            piece_on_next_square = self.board.get_piece(next_square)
            #TODO: "and enpassant is allowed"
            if isinstance(piece_on_next_square, Pawn):
                moves.append(Move(pos, next_square, pawn))

    def get_rook_moves(self, pos, moves):
        pass

    def get_knight_moves(self, pos, moves):
        pass

    def get_bishop_moves(self, pos, moves):
        pass

    def get_queen_moves(self, pos, moves):
        pass

    def get_king_moves(self, pos, moves):
        pass

    def get_is_piece_pinned_and_pin_direction(self, r, c):
        is_pinned = False
        pin_direction = ()
        for i in range(len(self.pins) - 1, -1, -1):
            if self.pins[i][0] == r and self.pins[i][1] == c:
                is_pinned = True
                if self.board[r][c][0] != "n":
                    pin_direction = (self.pins[i][2], self.pins[i][3])
                self.pins.remove(self.pins[i])
                return is_pinned, pin_direction
        return is_pinned, pin_direction

    def is_valid_move(self, x, y):
        return 0 <= x <= 7 and 0 <= y <= 7

    def slidable_pieces(self, r, c, moves, piece, is_pinned, pin_direction):
        start_row = r #to store the start value
        start_col = c #to store the start value
        color = "w" if self.white_to_move else "b"

        for dx, dy in PIECE_DIRECTIONS[piece]:
            r, c = start_row, start_col #set start value
            while True:
                r += dx
                c += dy
                if not self.is_valid_move(r, c):
                    break
                if is_pinned:
                    if pin_direction != (dx, dy) and pin_direction != (-dx, -dy):
                        break

                target_square = self.board[r][c]
                if target_square == "--":
                    moves.append(Move((start_row, start_col), (r, c), self.board))
                elif target_square[0] != color:
                    moves.append(Move((start_row, start_col), (r, c), self.board))  # capture
                    break
                else:
                    break  # blocked by same color