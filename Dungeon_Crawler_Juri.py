import random
import time
import sys
import os
#import pynput
import MazeGenerator as MG

def print_banner(text):
    print("              " + "#"* (len(text) + 4))
    print("              # " + text + " #")
    print("              " + "#"* (len(text) + 4))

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


class Weapon(Item):
    def __init__(self, name, price, count, description, damage):
        self.name = name
        self.price = price
        self.count = count
        self.description = description
        self.damage = damage


class Fist(Weapon):
    def __init__(self, level):
        self.level = level
        self.name = "a fist"
        self.price = 0
        self.count = 0
        self.decription = "regular fists"
        self.damage = 5 + 5*(self.level - 1)


class Armor(Item):
    def __init__(self, name, price, count, description, densityQuotient, durability):
        self.name = name
        self.price = price
        self.count = count
        self.description = description
        self.densityQuotient = densityQuotient
        self.durability = durability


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
        self.description = ""

    def use(self, h):
        h.health = h.max
        h.backpack["heal p"] -= 1


class StrengthPotion(Item):
    def __init__(self):
        self.name = "strength potion"
        self.price = 1
        self.count = 1
        self.description = ""

    def use(self, h):
        h.rage = True
        h.backpack["strength p"] -= 1


class Hero(Character):
    def __init__(self): #map
        self.name = "Hero"
        self.max = 20
        self.health = 20
        self.strength = 2
        self.gold = 20
        self.level = 1
        self.backpack = {"heal p": 0, "strength p": 0}
        self.armor = NoArmor() #set Armor of player to temp Armor
        #self.y, self.x = map.entrance #xPos and yPos of player in map
        #self.orientation = 0 #Orientation of player in map
        self.rage = False
        self.weapon = Fist(self.level)

    def print_status(self):
        print("The {} has {} health,"
              " has a strength of {},"
              " has {}, which does {} damage, as an attack weapon,"
              " has {} with {} durability and carries {} gold,"
              " {} heal potions and {} strength potions.".format(self.name, self.health,
                                                                 self.strength, self.weapon.name,
                                                                 self.weapon.damage, self.armor.name,
                                                                 self.armor.durability if self.armor.name != "no Armor"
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
        enemy.description()
        while enemy.alive() and self.alive():
            print("1. attack\n"
                "2. use a heal potion\n"
                "3. use a strength potion\n"
                "4. receive info")
            action = int(input("What do you do?: "))
            if action == 1:
                self.attack(enemy)
                enemy.attack(self)
            elif action == 2:
                if self.backpack["heal p"] == 0:
                    "You don't have a heal potion."
                else:
                    self.backpack["heal p"].use(self)
            elif action == 3:
                if self.backpack["strength p"] == 0:
                    "You don't have a strength potion."
                else:
                    self.backpack["strength p"].use(self)
            else:
                self.print_status()
                enemy.print_status()
        if self.alive():
            print("you defeated the {}".format(enemy.name))
            self.level += 1
            self.gold += enemy.gold
            self.health = self.max

        else:
            print("The Hero died. You lost!")
            #Spiel beenden mit os und sys


class Goblin(Character):
    def __init__(self, level):
        self.name = "Goblin"
        self.level = level
        self.max = 20 + 5*(self.level - 1)
        self.health = 20 + 5*(self.level - 1)
        self.strength = 1
        self.gold = 5
        self.armor = NoArmor()
        self.weapon = Fist(self.level)
        self.miss = 50

    def description(self):
        print("You see a Goblin\n")

    def pic(self):
        print("Pic")

    def attack(self, player):
        m = random.randint(1, 101)
        if m <= self.miss:
            player.health -= player.armor.densityQuotient*self.strength*self.weapon.damage
        if player.armor.name != "no Armor":
            player.armor.durability -= 1
        player.renew_armor()





def main():
    hero = Hero()
    print(type(hero.armor))
    goblin = Goblin(1)
    hero.fight_sequence(goblin)



main()
