from data.classes.classifications import *

class Piece:
    def __init__(self, pieceTypeNum, colorIndex):
        self.pieceType = Animal(pieceTypeNum)
        self.color = [(255, 0, 0), (0, 0, 255), (212, 175, 55)][colorIndex] # red, blue, gold
        self.position = (1, 1)
        self.movementPattern = [self.frog, self.turtle, self.snake, self.gator][pieceTypeNum]
        self.tile = None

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
        if self.tile.cornerType == None:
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
            if row == 0:
                rowImpulse += 1
            else:
                rowImpulse -= 1
                
            if col == 0:
                colImpulse += 1
            else:
                colImpulse -= 1
            
        return (row + rowImpulse, col + colImpulse)
    
    def turtle(self, x, y, board):
        return

    def snake(self,  x, y, board):
        return

    def gator(self,  x, y, board):
        return

