import random
import time
import sys
import os
import keyboard
from math import ceil
import MazeGenerator as MG

class Shop:
    def __init__(self):
        self.items = []

    def start(self, player):
        os.system('cls')
        self.choosPosiItems(player)
        self.printShop()
        input()

    def choosPosiItems(self, player):
        heal = HealPotion
        heal.description = "heal potion"
        heal.price = 5
        heal.count = 1

        strength = StrengthPotion
        strength.description = "strength potion"
        strength.price = 10
        strength.count = 1

        ironArmor = IronArmor
        ironArmor.description = "iron Armor"
        ironArmor.price = 30
        ironArmor.count = 1
        
        ironSword = IronSword
        ironSword.description = "iron Sword"
        ironSword.price = 30
        ironSword.count = 1

        fist = Fist
        fist.description = "Upgrades for your Fist"
        fist.price = 20
        fist.count = 1

        if player.floor <= 5:
            r = random.randint(4, 8)
            heal.count = r
            strength.count = r
            self.items.append(heal)
            self.items.append(strength)
            self.items.append(fist)

        elif 5 < player.floor <= 10:
            r = random.randint(8, 16)
            heal.count = r
            strength.count = r
            self.items.append(heal)
            self.items.append(strength)
            self.items.append(fist)

            r = random.randint(1, 2)

            if r == 1:
                self.items.append(ironArmor)
            if r == 2:
                self.items.append(ironSword)

        elif player.floor > 10:
            r = random.randint(20, 40)
            heal.count = r
            strength.count = r
            self.items.append(heal)
            self.items.append(strength)
            self.items.append(ironArmor)
            self.items.append(ironSword)
            self.items.append(fist)

    def printShop(self):
        for i in self.items:
            print(i.count + " " + i.description + "s for " + i.price + " Gold")


class Spawn:
    def mobSpawn(self, player):
        if (self.doMobSpawn(10+(player.floor*player.floor)*0.08) if (10+(player.floor*player.floor)*0.08) <= 70 else self.doMobSpawn(70)):
            if player.floor <= 5:
                player.fight_sequence(Goblin(player.level))

            elif 5 < player.floor <= 10:
                if random.randint(0, 100)<= 20:
                    player.fight_sequence(Giant(player.floor))
                else:
                    player.fight_sequence(Goblin(player.floor - 5))

            elif 10 < player.floor:
                rnd = random.randint(0, 100)
                if rnd <= 10:
                    player.fight_sequence(Dragon(player.floor))
                elif rnd <= 40:
                    player.fight_sequence(Giant(player.floor - 5))
                else:
                    player.fight_sequence(Goblin(player.floor - 10))


    def doMobSpawn(self, chance):
        return True if random.randint(1, 101)<=chance else False

class Map:
    def __init__(self, height, width):
        self.map = MG.generateMaze(height, width)
        self.entrance = MG.getEntrance(self.map)
        self.exit = MG.getExit(self.map)
        self.NORTH = 0
        self.EAST = 1
        self.SOUTH = 2
        self.WEST = 3
        self.TEST = -5
        self.hallWay = open('ascii_art/hallway3d.txt', 'r').read().splitlines()[1:]
        self.disToWall = 0
        self.height = height
        self.width = width

    def walkThrouMap(self, player, shop):
        player.isMoveable = True
        self.drawWay(player)
        while player.isMoveable:
            try:
                if keyboard.is_pressed('up'):
                    Spawn().mobSpawn(player)
                    player.walkInOri(self)
                    self.drawWay(player)
                    time.sleep(.2)
                elif keyboard.is_pressed('down'):
                    Spawn().mobSpawn(player)
                    player.walkInOpOri(self)
                    self.drawWay(player)
                    time.sleep(.2)
                elif keyboard.is_pressed('right'):
                    player.changeOri(1)
                    self.drawWay(player)
                    time.sleep(.2)
                elif keyboard.is_pressed('left'):
                    player.changeOri(3)
                    self.drawWay(player)
                    time.sleep(.2)
                elif keyboard.is_pressed('t'):
                    player.isMoveable = False
                elif keyboard.is_pressed('i'):
                    player.openInv()
                if player.y == self.exit[0] and player.x == self.exit[1]:
                    self.map = MG.generateMaze(self.height, self.width)
                    self.entrance = MG.getEntrance(self.map)
                    self.exit = MG.getExit(self.map)
                    shop.start(player)
                    player.floor += 1
                    player.y, player.x = self.entrance
                    player.orientation = 0
                    self.drawWay(player)
            except:
                print("Error")
                break

    def updateHallWay(self, updatePos, startPos, steps, toUpdate):
        self.hallWay[updatePos] = self.hallWay[updatePos][:startPos] + toUpdate + self.hallWay[updatePos][startPos + steps:]

    def drawWay(self, player):
        os.system('cls')
        self.drawPlayerOnMap(player)
        MG.printMaze(self.map)
        self.hallWay = open('ascii_art/hallway3d.txt', 'r').read().splitlines()[1:]
        dtw = self.getDisTodWallFront(player)
        if(dtw == 0):
            for i in range(15):
                self.updateHallWay(i + 4, 9, 27, '                           ')
            self.updateHallWay(18, 9, 27, '___________________________')

        elif(dtw == 1):
            for i in range(9):
                self.updateHallWay(i + 7, 15, 15, '               ')
            self.updateHallWay(15, 15, 15, '_______________')

        elif(dtw == 2):
            for i in range(6):
                self.updateHallWay(i + 9, 19, 7, '       ')
            self.updateHallWay(13, 19, 7, '_______')

        wtr = self.getWaysRight(player)
        wtl = self.getWaysLeft(player)

        if (0 in wtl and dtw >= 0):
            self.updateHallWay(3, 2, 5, '_____')
            self.updateHallWay(18, 2, 6, '______')
            self.updateHallWay(19, 6, 2, '  ')
            self.updateHallWay(20, 4, 2, '  ')
            self.updateHallWay(21, 2, 2, '  ')

        if (1 in wtl and dtw >= 1):
            for i in range(13):
                self.updateHallWay(i + 5, 9, 1, '|')
            self.updateHallWay(6, 10, 3, '___')
            self.updateHallWay(15, 10, 4, '____')
            self.updateHallWay(16, 12, 2, '  ')
            self.updateHallWay(17, 10, 2, '  ')
                
        if (2 in wtl and dtw >= 2):
            for i in range(7):
                self.updateHallWay(i + 8, 15, 1, '|')
            self.updateHallWay(8, 16, 1, '_')
            self.updateHallWay(13, 16, 2, '__')
            self.updateHallWay(14, 16, 2, '  ')



        if (0 in wtr and dtw >= 0):
            self.updateHallWay(3, 38, 5, '_____')
            self.updateHallWay(18, 37, 6, '______')
            self.updateHallWay(19, 37, 2, '  ')
            self.updateHallWay(20, 39, 2, '  ')
            self.updateHallWay(21, 41, 2, '  ')
                  
        if (1 in wtr and dtw >= 1):
            for i in range(13):
                self.updateHallWay(i + 5, 35, 1, '|')
            self.updateHallWay(6, 32, 3, '___')
            self.updateHallWay(15, 31, 4, '____')
            self.updateHallWay(16, 31, 2, '  ')
            self.updateHallWay(17, 33, 2, '  ')
                
        if (2 in wtr and dtw >= 2):
            for i in range(7):
                self.updateHallWay(i + 8, 29, 1, '|')
            self.updateHallWay(8, 28, 1, '_')
            self.updateHallWay(13, 27, 2, '__')
            self.updateHallWay(14, 27, 2, '  ')


        for i in self.hallWay:
            print(i)

    def getDisTodWallFront(self, player): #extremly inefficient
        if player.orientation == self.NORTH:            
            try:
                if self.map[player.y - 3][player.x] == 'c' and self.map[player.y - 2][player.x] == 'c' and self.map[player.y - 1][player.x] == 'c':
                    return 3
                elif self.map[player.y - 2][player.x] == 'c' and self.map[player.y - 1][player.x] == 'c':
                    return 2
                elif self.map[player.y - 1][player.x] == 'c':
                    return 1
                elif self.map[player.y - 1][player.x] == 'w':
                    return 0
                else:
                    return 3

            except IndexError:
                try:
                    if self.map[player.y - 2][player.x] == 'c' and self.map[player.y - 1][player.x] == 'c':
                        return 2
                    elif self.map[player.y - 1][player.x] == 'c':
                        return 1
                    elif self.map[player.y - 1][player.x] == 'w':
                        return 0
                    else:
                        return 3

                except IndexError:
                        try:
                            if self.map[player.y - 1][player.x] == 'c':
                                return 1
                            elif self.map[player.y - 1][player.x] == 'w':
                                return 0
                            else:
                                return 3

                        except IndexError:
                            try:
                                if self.map[player.y - 1][player.x] == 'w':
                                    return 0
                                else:
                                    return 3

                            except IndexError:
                                return 0

        elif player.orientation == self.EAST:            
            try:
                if self.map[player.y][player.x + 3] == 'c' and self.map[player.y][player.x + 2] == 'c' and self.map[player.y][player.x + 1] == 'c':
                    return 3
                elif self.map[player.y][player.x + 2] == 'c' and self.map[player.y][player.x + 1] == 'c':
                    return 2
                elif self.map[player.y][player.x + 1] == 'c':
                    return 1
                elif self.map[player.y][player.x + 1] == 'w':
                    return 0
                else:
                    return 3

            except IndexError:
                try:
                    if self.map[player.y][player.x + 2] == 'c' and self.map[player.y][player.x + 1] == 'c':
                        return 2
                    elif self.map[player.y][player.x + 1] == 'c':
                        return 1
                    elif self.map[player.y][player.x + 1] == 'w':
                        return 0
                    else:
                        return 3

                except IndexError:
                        try:
                            if self.map[player.y][player.x + 1] == 'c':
                                return 1
                            elif self.map[player.y][player.x + 1] == 'w':
                                return 0
                            else:
                                return 3

                        except IndexError:
                            try:
                                if self.map[player.y][player.x + 1] == 'w':
                                    return 0
                                else:
                                    return 3

                            except IndexError:
                                return 0
                                
        elif player.orientation == self.SOUTH:            
            try:
                if self.map[player.y + 3][player.x] == 'c' and self.map[player.y + 2][player.x] == 'c' and self.map[player.y + 1][player.x] == 'c':
                    return 3
                elif self.map[player.y + 2][player.x] == 'c' and self.map[player.y + 1][player.x] == 'c':
                    return 2
                elif self.map[player.y + 1][player.x] == 'c':
                    return 1
                elif self.map[player.y + 1][player.x] == 'w':
                    return 0
                else:
                    return 3

            except IndexError:
                try:
                    if self.map[player.y + 2][player.x] == 'c' and self.map[player.y + 1][player.x] == 'c':
                        return 2
                    elif self.map[player.y + 1][player.x] == 'c':
                        return 1
                    elif self.map[player.y + 1][player.x] == 'w':
                        return 0
                    else:
                        return 3

                except IndexError:
                        try:
                            if self.map[player.y + 1][player.x] == 'c':
                                return 1
                            elif self.map[player.y + 1][player.x] == 'w':
                                return 0
                            else:
                                return 3

                        except IndexError:
                            try:
                                if self.map[player.y + 1][player.x] == 'w':
                                    return 0
                                else:
                                    return 3

                            except IndexError:
                                return 0
                                
        elif player.orientation == self.WEST:            
            try:
                if self.map[player.y][player.x - 3] == 'c' and self.map[player.y][player.x - 2] == 'c' and self.map[player.y][player.x - 1] == 'c':
                    return 3
                elif self.map[player.y][player.x - 2] == 'c' and self.map[player.y][player.x - 1] == 'c':
                    return 2
                elif self.map[player.y][player.x - 1] == 'c':
                    return 1
                elif self.map[player.y][player.x - 1] == 'w':
                    return 0
                else:
                    return 3

            except IndexError:
                try:
                    if self.map[player.y][player.x - 2] == 'c' and self.map[player.y][player.x - 1] == 'c':
                        return 2
                    elif self.map[player.y][player.x - 1] == 'c':
                        return 1
                    elif self.map[player.y][player.x - 1] == 'w':
                        return 0
                    else:
                        return 3

                except IndexError:
                        try:
                            if self.map[player.y][player.x - 1] == 'c':
                                return 1
                            elif self.map[player.y][player.x - 1] == 'w':
                                return 0
                            else:
                                return 3

                        except IndexError:
                            try:
                                if self.map[player.y][player.x - 1] == 'w':
                                    return 0
                                else:
                                    return 3

                            except IndexError:
                                return 0
            try:
                if self.map[player.y][player.x - 3] == 'c' and self.map[player.y][player.x - 2] == 'c' and self.map[player.y][player.x - 1] == 'c':
                    return 3
                elif self.map[player.y][player.x - 2] == 'c' and self.map[player.y][player.x - 1] == 'c':
                    return 2
                elif self.map[player.y][player.x - 1] == 'c':
                    return 1
                elif self.map[player.y][player.x - 1] == 'w':
                    return 0
                else:
                    return 3

            except IndexError:
                return 0

        elif player.orientation == self.TEST:
            return 3

    def getWaysRight(self, player):
        if player.orientation == self.NORTH:
            send = []
            try:
                if self.map[player.y - 3][player.x + 1] == 'c' and self.getDisTodWallFront(player) >= 3:
                    send.append(3)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y - 2][player.x + 1] == 'c' and self.getDisTodWallFront(player) >= 2:
                    send.append(2)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y - 1][player.x + 1] == 'c' and self.getDisTodWallFront(player) >= 1:
                    send.append(1)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y][player.x + 1] == 'c':
                    send.append(0)
            except IndexError:
                temp = 1

            return send

        if player.orientation == self.EAST:
            send = []
            try:
                if self.map[player.y + 1][player.x + 3] == 'c' and self.getDisTodWallFront(player) >= 3:
                    send.append(3)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y + 1][player.x + 2] == 'c' and self.getDisTodWallFront(player) >= 2:
                    send.append(2)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y + 1][player.x + 1] == 'c' and self.getDisTodWallFront(player) >= 1:
                    send.append(1)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y + 1][player.x] == 'c':
                    send.append(0)
            except IndexError:
                temp = 1
            
            return send

        if player.orientation == self.SOUTH:
            send = []
            try:
                if self.map[player.y + 3][player.x - 1] == 'c' and self.getDisTodWallFront(player) >= 3:
                    send.append(3)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y + 2][player.x - 1] == 'c' and self.getDisTodWallFront(player) >= 2:
                    send.append(2)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y + 1][player.x - 1] == 'c' and self.getDisTodWallFront(player) >= 1:
                    send.append(1)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y][player.x - 1] == 'c':
                    send.append(0)
            except IndexError:
                temp = 1
            
            return send

        if player.orientation == self.WEST:
            send = []
            try:
                if self.map[player.y - 1][player.x - 3] == 'c' and self.getDisTodWallFront(player) >= 3:
                    send.append(3)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y - 1][player.x - 2] == 'c' and self.getDisTodWallFront(player) >= 2:
                    send.append(2)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y - 1][player.x - 1] == 'c' and self.getDisTodWallFront(player) >= 1:
                    send.append(1)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y - 1][player.x] == 'c':
                    send.append(0)
            except IndexError:
                temp = 1
            
            return send

        if player.orientation == self.TEST:
            return [3, 2, 1, 0]

    def getWaysLeft(self, player):
        if player.orientation == self.NORTH:
            send = []
            try:
                if self.map[player.y - 3][player.x - 1] == 'c' and self.getDisTodWallFront(player) >= 3:
                    send.append(3)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y - 2][player.x - 1] == 'c' and self.getDisTodWallFront(player) >= 2:
                    send.append(2)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y - 1][player.x - 1] == 'c' and self.getDisTodWallFront(player) >= 1:
                    send.append(1)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y][player.x - 1] == 'c':
                    send.append(0)
            except IndexError:
                temp = 1

            return send

        if player.orientation == self.EAST:
            send = []
            try:
                if self.map[player.y - 1][player.x + 3] == 'c' and self.getDisTodWallFront(player) >= 3:
                    send.append(3)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y - 1][player.x + 2] == 'c' and self.getDisTodWallFront(player) >= 2:
                    send.append(2)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y - 1][player.x + 1] == 'c' and self.getDisTodWallFront(player) >= 1:
                    send.append(1)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y - 1][player.x] == 'c':
                    send.append(0)
            except IndexError:
                temp = 1

            return send

        if player.orientation == self.SOUTH:
            send = []
            try:
                if self.map[player.y + 3][player.x + 1] == 'c' and self.getDisTodWallFront(player) >= 3:
                    send.append(3)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y + 2][player.x + 1] == 'c' and self.getDisTodWallFront(player) >= 2:
                    send.append(2)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y + 1][player.x + 1] == 'c' and self.getDisTodWallFront(player) >= 1:
                    send.append(1)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y][player.x + 1] == 'c':
                    send.append(0)
            except IndexError:
                temp = 1

            return send

        if player.orientation == self.WEST:
            send = []
            try:
                if self.map[player.y + 1][player.x - 3] == 'c' and self.getDisTodWallFront(player) >= 3:
                    send.append(3)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y + 1][player.x - 2] == 'c' and self.getDisTodWallFront(player) >= 2:
                    send.append(2)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y + 1][player.x - 1] == 'c' and self.getDisTodWallFront(player) >= 1:
                    send.append(1)
            except IndexError:
                temp = 1

            try:
                if self.map[player.y + 1][player.x] == 'c':
                    send.append(0)
            except IndexError:
                temp = 1

            return send

        if player.orientation == self.TEST:
            return [3, 2, 1, 0]

    def drawPlayerOnMap(self, player):
        if player.orientation == self.NORTH:
            self.map[player.y][player.x] = '🠕'
        if player.orientation == self.EAST:
            self.map[player.y][player.x] = '➝'
        if player.orientation == self.SOUTH:
            self.map[player.y][player.x] = '🠗'
        if player.orientation == self.WEST:
            self.map[player.y][player.x] = '🠔'

class Character:
    def __init__(self, name, health, strength, level, armor, weapon, gold):
        self.name = name
        self.health = health
        self.max = health
        self.strength = strength
        self.level = level
        self.armor = armor
        self.weapon = weapon
        self.gold = gold

    def print_status(self):
        print("The {} has {} health, has a strength of {},"
              " has {}, which does {} damage, as an attack weapon,"
              " has {} with {} durability and carries {} gold.".format(self.name, self.health, self.strength,
                                                                       self.weapon.name, self.weapon.damage,
                                                                       self.armor.name, self.armor.durability
                                                                                     if self.armor.name != "no Armor"
                                                                                     else "infinite", self.gold))

    def alive(self):
        if self.health > 0:
            return True
        else:
            return False

    def renew_armor(self):
        if self.armor.durability == 0:
            self.armor = NoArmor()
        else:
            pass

class Item:
    def __init__(self, name, price, count, description):
        self.name = name
        self.price = price
        self.count = count
        self.description = description

    def __str__(self):
        return (self.count + " " + self.description + "s for " + self.price + " Gold")
    
    def pack(self, backpack):
        backpack.append(self)

    def print(self):
        str(self.name)
        filepath ="ascii_art/" + self.name + ".txt"
        itemtemp = open(filepath, 'r')
        lines = itemtemp.read().splitlines()
        for line in lines:
            print(line.replace('\\033[','\u001b['))
            time.sleep(.05)
        
        itemtemp.close


class Weapon(Item):
    def __init__(self, name, price, count, description, damage):
        self.name = name
        self.price = price
        self.count = count
        self.description = description
        self.damage = damage
    
    def update(self):
        pass

    def buy(self, player):
        player.weapon = self

class Fist(Weapon):
    def __init__(self, level):
        self.level = level
        self.name = "a fist"
        self.price = 0
        self.count = 1
        self.decription = "regular fists"
        self.damage = 5 + 5*(self.level - 1)
    
    def update(self):
        self.level += 1
        self.damage = 5 + 5*(self.level - 1)

    def buy():
        pass

class IronSword(Weapon):
    def __init__(self):
        self.name = "an Iron Sword"
        self.price = 50
        self.count = 1
        self.decription = "Iron Sword"
        self.damage = 15


class Armor(Item):
    def __init__(self, name, price, count, description, densityQuotient, durability):
        self.name = name
        self.price = price
        self.count = count
        self.description = description
        self.densityQuotient = densityQuotient
        self.durability = durability

    def buy(self, player):
        player.armor = self

class NoArmor(Armor):
    def __init__(self):
        self.name = "no Armor"
        self.price = 0
        self.count = 0
        self.description = ""
        self.densityQuotient = 1
        self.durability = -1

class IronArmor(Armor):
    def __init__(self):
        self.name = "an Iron Armor"
        self.price = 30
        self.count = 2
        self.description = ""
        self.densityQuotient = 0.5
        self.durability = 10


class HealPotion(Item):
    def __init__(self):
        self.name = "heal potion"
        self.price = 1
        self.count = 1
        self.description = "heal potion"

    def use(self, h):
        h.health = h.max
        h.backpack["heal p"] -= 1

    def buy(self, player):
        player.backpack["heal p"] += 1

class StrengthPotion(Item):
    def __init__(self):
        self.name = "strength potion"
        self.price = 1
        self.count = 1
        self.description = "strength potion"

    def use(self, h):
        h.rage = True
        h.backpack["strength p"] -= 1

    def buy(self, player):
        player.backpack["strength p"] += 1


class Hero(Character):
    def __init__(self, map):
        self.name = "Hero"
        self.max = 20
        self.health = 20
        self.strength = 2
        self.gold = 20
        self.level = 1
        self.floor = 1
        self.backpack = {"heal p": 0, "strength p": 100}
        self.armor = NoArmor() #set Armor of player to temp Armor
        self.y, self.x = map.entrance #xPos and yPos of player in map
        self.orientation = 0 #Orientation of player in map
        self.rage = False
        self.weapon = Fist(self.level)
        self.isMoveable = False

    def print_status(self):
        print("The {} has {} health,"
              " has a strength of {},"
              " has {}, which does {} damage, as an attack weapon,"
              " has {} with {} durability and carries {} gold,"
              " {} heal potions and {} strength potions.".format(self.name, self.health,
                                                                 self.strength, self.weapon.name,
                                                                 self.weapon.damage, self.armor.name,
                                                                 self.armor.durability if self.armor.durability != -1
                                                                               else "infinite",
                                                                 self.gold,
                                                                 self.backpack["heal p"], self.backpack["strength p"]))

    def pic(self):
        print("Pic")
        
    def attack(self, enemy):
        enemy.health -= enemy.armor.densityQuotient*(self.strength*2 if self.rage else self.strength)*self.weapon.damage
        if type(enemy.armor) != "NoArmor":
            enemy.armor.durability -= 1
        enemy.renew_armor()

    def fight_sequence(self, enemy):
        os.system('cls')
        enemy.pic()
        enemy.description()
        while enemy.alive() and self.alive():
            try:
                print("1. attack\n"
                    "2. use a heal potion\n"
                    "3. use a strength potion\n"
                    "4. receive info")
                action = int(input("What do you do?: "))
                os.system('cls')
                if action == 1:
                    self.attack(enemy)
                    enemy.attack(self)
                elif action == 2:
                    if self.backpack["heal p"] == 0:
                        print("You don't have a heal potion.\n")
                    else:
                        HealPotion().use(self)
                        enemy.attack(self)
                elif action == 3:
                    if self.backpack["strength p"] == 0:
                        print("You don't have a strength potion.\n")
                    else:
                        StrengthPotion().use(self)
                        enemy.attack(self)
                elif action == 4:
                    self.print_status()
                    enemy.print_status()
                    print("\n")
            except:
                os.system('cls')
                print("try again.\n")
        if self.alive():
            print("you defeated the {}".format(enemy.name))
            self.level += 1
            self.max += 5
            self.weapon.update()
            self.gold += enemy.gold
            self.health = self.max
            self.rage = False
            input("Pres Enter to continue")

        else:
            print("The Hero died. You lost!\n")
            self.print_status()
            enemy.print_status()
            sys.exit()

    def changeOri(self, numOfChange):
        for i in range(numOfChange):
            self.orientation += 1
            if self.orientation <= -1:
                self.orientation = 3
            elif self.orientation >= 4:
                self.orientation = 0

    def walkInOri(self, map):
        map.map[self.y][self.x] = 'c'
        if self.orientation == map.NORTH:
            if map.getDisTodWallFront(self) >= 1:
                self.y -= 1
        
        elif self.orientation == map.EAST:
            if map.getDisTodWallFront(self) >= 1:
                self.x += 1
            
        elif self.orientation == map.SOUTH:
            if map.getDisTodWallFront(self) >= 1:
                self.y += 1

        elif self.orientation == map.WEST:
            if map.getDisTodWallFront(self) >= 1:
                self.x -= 1
        else:
            map.drawPlayerOnMap(self)
            
    def walkInOpOri(self, map):
        self.changeOri(2)
        self.walkInOri(map)
        self.changeOri(2)

          
class Goblin(Character):
    def __init__(self, level):
        self.name = "Goblin"
        self.level = level
        self.max = 20 + 5*(self.level - 1)
        self.health = 20 + 5*(self.level - 1)
        self.strength = 1
        self.gold = 5
        self.armor = NoArmor() if random.randint(1, 30) >= self.level else IronArmor()
        self.weapon = Fist(self.level) if random.randint(1, 30) >= self.level else IronSword()
        self.miss = 50

    def description(self):
        print("You see a Goblin\n")

    def pic(self):
        str(self.name)
        filepath ="ascii_art/" + self.name.lower() + ".txt"
        itemtemp = open(filepath, 'r')
        lines = itemtemp.read().splitlines()
        for line in lines:
            print(line.replace('\\033[','\u001b['))
            time.sleep(.05)
        
        itemtemp.close

    def attack(self, player):
        m = random.randint(1, 101)
        if m <= self.miss:
            player.health -= player.armor.densityQuotient*self.strength*self.weapon.damage
        if player.armor.name != "no Armor":
            player.armor.durability -= 1
        player.renew_armor()
           
class Giant(Character):
    def __init__(self, level):
        self.name = "Giant"
        self.level = level
        self.max = 60 + 5*(self.level - 1)
        self.health = 60 + 5*(self.level - 1)
        self.strength = 2
        self.gold = 15
        self.armor = NoArmor() if random.randint(1, 35) >= self.level else IronArmor()
        self.weapon = Fist(self.level) if random.randint(1, 35) >= self.level else IronSword()
        self.miss = 70

    def description(self):
        print("You see a Giant\n")

    def attack(self, player):
        m = random.randint(1, 101)
        if m <= self.miss:
            player.health -= player.armor.densityQuotient*self.strength*self.weapon.damage
        if player.armor.name != "no Armor":
            player.armor.durability -= 1
        player.renew_armor()
        
    def pic(self):
        str(self.name)
        filepath ="ascii_art/" + self.name.lower() + ".txt"
        itemtemp = open(filepath, 'r')
        lines = itemtemp.read().splitlines()
        for line in lines:
            print(line.replace('\\033[','\u001b['))
            time.sleep(.05)
        
        itemtemp.close
            
class Dragon(Character):
    def __init__(self, level):
        self.name = "Dragon"
        self.level = level
        self.max = 100 + 5*(self.level - 1)
        self.health = 100 + 5*(self.level - 1)
        self.strength = 3
        self.gold = 30
        self.armor = NoArmor() if random.randint(1, 40) >= self.level else IronArmor()
        self.weapon = Fist(self.level) if random.randint(1, 40) >= self.level else IronSword()
        self.miss = 90

    def description(self):
        print("You see a Dragon\n")

    def attack(self, player):
        m = random.randint(1, 101)
        if m <= self.miss:
            player.health -= player.armor.densityQuotient*self.strength*self.weapon.damage
        if player.armor.name != "no Armor":
            player.armor.durability -= 1
        player.renew_armor()
        
    def pic(self):
        str(self.name)
        filepath ="ascii_art/" + self.name.lower() + ".txt"
        itemtemp = open(filepath, 'r')
        lines = itemtemp.read().splitlines()
        for line in lines:
            print(line.replace('\\033[','\u001b['))
            time.sleep(.05)
        
        itemtemp.close


def Consol(player, map, inp):
    if 'god on' in inp:
        player.health = 9999999
    elif 'god off' in inp:
        player.health = player.max

def main(): 
    test = Map(10, 20)

    player = Hero(test)
    player.strength = 1000
    #player.weapon = IronSword()

    shop = Shop()
    test.walkThrouMap(player, shop)

main()