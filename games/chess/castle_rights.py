class CastleRights():

    def __init__(self):
        self.ks = True
        self.qs = True

    def disallow(self):
        self.ks = False
        self.qs = False