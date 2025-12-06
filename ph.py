import time
import os



class InvalidNameException(Exception):
    pass

class HealthBelowZeroException(Exception):
    pass

class NotEnoughGoldException(Exception):
    pass




class Warrior:
    def __init__(self, nickname):
        self.nickname = nickname
        self.health = 100
        self.gold = 0

    def display_status(self):
        print(f"{self.nickname} - Health: {self.health} - Gold: {self.gold}")

    def battle_monster(self):
        print("You fight a monster!")
        self.health -= 10
        self.gold += 1

        try:
            if self.health < 0:
                raise HealthBelowZeroException("Health cannot be below 0!")
        except HealthBelowZeroException as e:
            print(e)
            self.health = 0  # Fix health
        print("Result: -10 health, +1 gold")

    def store(self):
        print("[1] 1 gold → +20 health")
        print("[2] 4 gold → full health (100)")
        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Yanlis secim")
            return

        try:
            if choice == 1:
                if self.gold < 1:
                    raise NotEnoughGoldException(f"Not enough gold! Current: {self.gold}")
                self.gold -= 1
                self.health += 20
                print("Can +20 alındı (-1 gold)")

            elif choice == 2:
                if self.gold < 4:
                    raise NotEnoughGoldException(f"Not enough gold! Current: {self.gold}")
                self.gold -= 4
                self.health = 100
                print("Can 100 alındı (-4 gold)")

            else:
                print("Yanlis secim")

        except NotEnoughGoldException as e:
            print(e)




isPlay = True

print("Welcome to Battle Monsters!")

while isPlay:
    time.sleep(1)
    nickname = input("Enter nickname for warrior: ")

    try:
        if not nickname.isalpha():
            raise InvalidNameException("Invalid nickname. Use only letters!")
        isMenu = True
    except InvalidNameException as e:
        print(e)
        time.sleep(2)
        os.system('cls')
        continue

    warrior = Warrior(nickname)

    while isMenu:
        print("\n--- MENU ---")
        print("[1] Display status")
        print("[2] Fight with Monsters")
        print("[3] Store")
        print("[4] Exit")

        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Sehv secim")
            continue

        if choice == 1:
            warrior.display_status()

        elif choice == 2:
            warrior.battle_monster()

        elif choice == 3:
            warrior.store()

        elif choice == 4:
            isPlay = False
            isMenu = False
            print("Game ended.")

        else:
            print("Sehv secim")

        time.sleep(1)
        os.system('cls')




class Book:
    pass

class BookNotFoundException(Exception):
    pass

try:
    raise BookNotFoundException("Book not found!")
except BookNotFoundException as e:
    print(e)
