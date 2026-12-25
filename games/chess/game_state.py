
from games.chess.board import Board
from games.chess.castle_move import CastleMove
from games.chess.castling import Castling
from games.chess.move import Move
from games.chess.pieces.king import King
from games.chess.pieces.rook import Rook
from games.chess.side import Side


class GameState:

    def __init__(self, is_player_white: bool):
        self.board = Board()
        self.engines_side = Side(self.board, not is_player_white, False)
        self.players_side = Side(self.board, is_player_white, True)
        self.player_to_move = is_player_white
        self.side_to_move = self.players_side if is_player_white else self.engines_side

    def make_move(self, move: Move):
        if isinstance(move, CastleMove):
            if self.side_to_move.castle_rights.is_allowed(move):
                Castling.castle(move, self.board, self.side_to_move)
                return
            else:
                raise ValueError("given a castle move even tho it is not allowed")
        if isinstance(move.piece, King) or isinstance(move.piece, Rook):
            move.piece.moved = True
        self.board.update_with(move)
        self.switch_side()

    def undo_move(self):
        pass

    def switch_side(self):
        self.player_to_move = not self.player_to_move
        self.side_to_move = self.players_side if self.player_to_move else self.engines_side

