from games.chess.castle_move import CastleMove


class CastleRights():

    def __init__(self):
        self.ks = True
        self.qs = True

    def disallow(self):
        self.ks = False
        self.qs = False

    def disallow_ks(self):
        self.ks = False

    def disallow_qs(self):
        self.ks = False

    def is_allowed(self, move: CastleMove) -> bool:
        return self.ks == self.qs == True and move.rook.moved == move.king.moved == False

    def allow(self):
        self.ks = True
        self.qs = True

    def allow_ks(self):
        self.ks = True

    def allow_qs(self):
        self.ks = True