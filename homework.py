import random


class Hero:
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength

    def greet(self):
        return f"Привет, я {self.name}, мой уровень {self.level}"

    def attack(self):
        self.strength -= 1
        return f"{self.name} наносит удар! (-1 силы)"

    def rest(self):
        self.health += 1
        return f"{self.name} отдыхает (+1 hp)"




class Warrior(Hero):
    def __init__(self, name, level, health, strength, stamina):
        super().__init__(name, level, health, strength)
        self.stamina = stamina

    def attack(self):
        return "Воин атакует мечом"


class Mage(Hero):
    def __init__(self, name, level, health, strength, mana):
        super().__init__(name, level, health, strength)
        self.mana = mana

    def attack(self):
        return "Маг кастует заклинание (Fireball)"


class Assassin(Hero):
    def __init__(self, name, level, health, strength, stealth):
        super().__init__(name, level, health, strength)
        self.stealth = stealth

    def attack(self):
        return "Ассасин в крысу атакует за спиной"





warrior = Warrior("Balthazar", 5, 120, 12, stamina=100)
mage = Mage("Maria", 4, 80, 6, mana=150)
assassin = Assassin("Shadow", 5, 90, 9, stealth=80)

heroes = {
    "Warrior": warrior,
    "Mage": mage,
    "Assassin": assassin,
}




choice = input("Выберите героя:\nWarrior / Mage / Assassin\n>>> ").strip().capitalize()

if choice not in heroes:
    print("Ошибка: нужно выбрать Warrior, Mage или Assasin.")

else:
    player = heroes[choice]
    enemy = random.choice([warrior, mage, assassin])
    enemy_name = type(enemy).__name__


    print(f"\nВы выбрали: {choice}")
    print(f"Противник: {enemy_name}\n")


    print(f"Твоя атака: {player.attack()}")
    print(f"Атака противника: {enemy.attack()}\n")



    if choice == enemy_name:
        print("Ничья!")
    elif (
        (choice == "Warrior" and enemy_name == "Assassin")
        or (choice == "Assassin" and enemy_name == "Mage")
        or (choice == "Mage" and enemy_name == "Warrior")
    ):
        print(f"{choice} победил!")
    else:
        print(f"{enemy_name} победил!")
