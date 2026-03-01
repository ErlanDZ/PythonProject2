class Hero:

    def __init__(self, name, level, health, strength):
        self.name_hero = name
        self.level_hero = level
        self.health_hero = health
        self.strength_hero = strength


    def greet(self):
        print( f"Привет, я {self.name_hero}, мой уровень {self.level_hero}")

    def attack(self):
        print(f"{self.name_hero} наносит удар!")
        self.health_hero -= 1
        print(f" здоровье {self.name_hero} {self.health_hero}")


    def rest(self):
        print(f"{self.name_hero} отдыхает")
        self.health_hero += 1
        print(f" здоровье {self.name_hero} {self.health_hero}")

hero1 = Hero("Naruto", "junior",50,50)
hero2 = Hero("Saske", "junior",50,50)

hero1.greet()
hero1.attack()
hero1.rest()

hero2.greet()
hero2.attack()
hero2.rest()








