import random

class Hero:
    def __init__(self, name, level, health, strength):
        self.name_hero = name
        self.level_hero = level
        self.health_hero = health
        self.strength_hero = strength

    def greet(self):
        print(f"Привет, я {self.name_hero}, мой уровень {self.level_hero}")

    def attack(self):
        print(f"{self.name_hero} наносит удар!")
        self.health_hero -= 1
        print(f" здоровье {self.name_hero} {self.health_hero}")

    def rest(self):
        print(f"{self.name_hero} отдыхает")
        self.health_hero += 1
        print(f" здоровье {self.name_hero} {self.health_hero}")


class Warrior(Hero):
    def __init__(self, name, level, health, strength, stamina):
        super().__init__(name, level, health, strength)
        self.warrior_stamina = stamina

    def attack(self):
        print(f"{self.name_hero} Воин атакует мечом!!")
        self.health_hero -= 1
        print(f" здоровье {self.name_hero} {self.health_hero}")



class Mage(Hero):
    def __init__(self, name, level, health, strength, mana):
        super().__init__(name,level, health,strength)
        self.mage_mana = mana

    def attack(self):
        print(f"{self.name_hero} Маг кастует заклинание!!")
        self.health_hero -= 1
        print(f" здоровье {self.name_hero} {self.health_hero}")

class Assassin(Hero):
    def __init__(self, name, level, health, strength, stealth ):
        super().__init__(name, level,health,strength)
        self.assassin_stealth = stealth

    def attack(self):
        print(f"{self.name_hero} Ассасин атакует из-под тишка!")
        self.health_hero -= 1
        print(f" здоровье {self.name_hero} {self.health_hero}")


warrior = Warrior("Warrior", 1, 5, 5,5)
mage = Mage("Mage", 1, 5, 5,5)
assassin = Assassin("Asassin", 1, 5, 5,5)

hero_selection = input("Выберите героя: Warrior / Mage / Assassin: ").lower()

if hero_selection == "warrior":
    player = warrior
elif hero_selection == "mage":
    player = mage
elif hero_selection == "assassin":
    player = assassin
else:
    print("Неверный выбор")

heroes = [warrior, mage, assassin]
random_enemy = random.choice(heroes)

#while random_enemy == player:
   # random_enemy = random.choice(heroes)

print("Вы выбрали:", player.name_hero)
print("Противник:", random_enemy.name_hero)

if player.name_hero == "Warrior" and random_enemy.name_hero == "Assassin":
    print("Warrior победил!")

elif player.name_hero == "Assassin" and random_enemy.name_hero == "Mage":
    print("Assassin победил!")

elif player.name_hero == "Mage" and random_enemy.name_hero == "Warrior":
    print("Mage победил!")

elif player.name_hero == random_enemy.name_hero:
    print("Ничья!")

else:

    print(random_enemy.name_hero, "победил!!!!!!")

