from data.classes.classifications import *

class Piece:
    def __init__(self, pieceTypeNum, colorIndex):
        self.pieceType = Animal(pieceTypeNum)
        self.colorType = Color(colorIndex)
        self.color = [(255, 0, 0), (0, 0, 255), (212, 175, 55)][colorIndex] # red, blue, gold
        
        self.movementPattern = [self.frog, self.turtle, self.snake, self.gator][pieceTypeNum]
        
        self.position = (1, 1)
        self.tile = None
        self.meatstickType = None

        self.recentCorner = None

        self.value = 1  # 0 cursed 1 not cursed

    def __str__(self):
        return f"{self.color} {self.pieceType}"

    def __repr__(self):
        return f"{self.color} {self.pieceType}"
    
    def movePattern(self, board):
        row = self.position[0]
        col = self.position[1]
        self.movementPattern(row, col, board)

    def frog(self, row, col, board):
        rowImpulse = 0
        colImpulse = 0
        if not self.tile.cornerType.is_outer:
            if row != 0:
                if board.tileBoard[row -1][col].player_on:
                    rowImpulse += 1
            if row != 3:
                if board.tileBoard[row +1][col].player_on:
                    rowImpulse -= 1
            if col != 0:
                if board.tileBoard[row][col-1].player_on:
                    colImpulse += 1
            if col != 3:
                if board.tileBoard[row][col+1].player_on:
                    colImpulse -= 1
        elif self.tile.player_on:
            rowImpulse = self.tile.cornerType.frog_impulse[0]
            colImpulse = self.tile.cornerType.frog_impulse[1]
        return (row + rowImpulse, col + colImpulse)
    
    def turtle(self, row, col, board):
        return (row, col)

    def snake(self,  row, col, board):
        if self.tile.cornerType != None:
            self.recentCorner = self.tile
        return (row + self.recentCorner.snake_impulse[0], col + self.recentCorner.snake_impulse[1])

    def gator(self,  row, col, board):
        return

