

class Player:
    def __init__(self, homePos):
        self.home = homePos
        self.pawn = (0, 0)
        return

    def collect(self, tile):
        return

    def place(self, row, col, board):
        if tile.home != self:
            return