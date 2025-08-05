import time
import os, sys

empty = "\033[3;30;40m■\033[0m"
playerOne = "\033[36m■\033[0m"
playerTwo = "\033[91m■\033[0m"
numberOfRows = 7
numberOfColumns = 6

class Game:
    def __init__(self):
        self.field = self.genField(numberOfColumns, numberOfRows)
        self.activePlayer = 1
        self.isRunning = True

    def genField(self, hight, width):
        temp = []
        for h in range(hight):
            temp2 = []
            for w in range(width):
                temp2.append(empty)
            temp.append(temp2)
        return(temp)
                
    def printField(self):
        temp = ""
        for i in range(len(self.field[0])):
            temp += str(i + 1) + " "
        print(temp)
        for h in range(len(self.field)):
            temp = ""
            for w in range(len(self.field[0])):
                temp += self.field[h][w] + " "
            print(temp)

    def changePlayer(self):
        self.activePlayer += 1
        if self.activePlayer > 2:
            self.activePlayer = 1

    def blockOfActivePlayer(self):
        if self.activePlayer == 1:
            return playerOne
        elif self.activePlayer == 2:
            return playerTwo

    def winning(self):
        for w in range (len(self.field[0]) - 3):
            for h in range (len(self.field)):
                if self.field[h][w] == self.field[h][w + 1] == self.field[h][w + 2] == self.field[h][w + 3] != empty:
                    if self.field[h][w] == playerOne:
                        return 1
                    elif self.field[h][w] == playerTwo:
                        return 2

        for w in range (len(self.field[0])):
            for h in range (len(self.field) - 3):
                if self.field[h][w] == self.field[h + 1][w] == self.field[h + 2][w] == self.field[h + 3][w] != empty:
                    if self.field[h][w] == playerOne:
                        return 1
                    elif self.field[h][w] == playerTwo:
                        return 2

        for w in range (3, len(self.field[0])):
            for h in range (len(self.field) - 3):
                if self.field[h][w] == self.field[h + 1][w - 1] == self.field[h + 2][w - 2] == self.field[h + 3][w - 3] != empty:
                    if self.field[h][w] == playerOne:
                        return 1
                    elif self.field[h][w] == playerTwo:
                        return 2

        for w in range (len(self.field[0]) - 3):
            for h in range (len(self.field) - 3):
                if self.field[h][w] == self.field[h + 1][w + 1] == self.field[h + 2][w + 2] == self.field[h + 3][w + 3] != empty:
                    if self.field[h][w] == playerOne:
                        return 1
                    elif self.field[h][w] == playerTwo:
                        return 2

class GameBlock:
    def __init__(self, GameField, x, y):
        self.isMoving = False
        self.xPos = x
        self.yPos = y
        if GameField.field[x][y] == empty:

            if GameField.activePlayer == 1:
                GameField.field[x][y] = playerOne
            else:
                GameField.field[x][y] = playerTwo

            GameField.printField()
            self.isMoving = True
            self.moveDown(GameField)
            GameField.changePlayer()
            
    def moveDown(self, GameField):
        while self.isMoving:
            try:
                if GameField.field[self.xPos + 1][self.yPos] == empty:
                    self.xPos = self.xPos + 1
                    if GameField.activePlayer == 1:
                        GameField.field[self.xPos][self.yPos] = playerOne
                    else:
                        GameField.field[self.xPos][self.yPos] = playerTwo
                    GameField.field[self.xPos - 1][self.yPos] = empty
                    os.system('cls')
                    GameField.printField()
                    time.sleep(.2)
                else:
                    self.isMoving = False
            except IndexError as error:
                self.isMoving = False
        
def runGame(fourInARow):
    while fourInARow.isRunning:
        try:
            os.system('cls')
            fourInARow.printField()
            x = int(input("Spieler 1: " + playerOne + "\nSpieler 2: " + playerTwo + "\nWelche Reihe Spieler " + str(fourInARow.activePlayer) + "?\n"))
            if 0 < x < numberOfRows + 1:
                GameBlock(fourInARow, 0, x - 1)
            win = fourInARow.winning()
            if win:
                fourInARow.isRunning = False
                print("Spieler " + str(win) + " hat gewonnen!!!")
        except ValueError:
            print('only int')
    checkDryAgain(fourInARow)

def checkDryAgain(fourInARow):
    temp = True
    while temp:
        inp = input("Noch mal? (y/n)\n")
        if inp == 'y':
            fourInARow.isRunning = True
            fourInARow = Game()
            runGame(fourInARow)
        elif inp == 'n':
            return
        else:
            print("Keine Gültige Eingabe\n")

def main():
    fourInARow = Game()
    runGame(fourInARow)
    
    
main()