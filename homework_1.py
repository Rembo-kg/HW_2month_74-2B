class Hero:

    def __init__(self, name, level, health, strength ):
        self.name = name
        self.level = level
        self.health = health
        self.strength  = strength

    def greet(self):
        return f"Привет, я {self.name}, Мой уровень {self.level}"

    def attack(self):
        self.strength -= 1
        return f"{self.name} наносит удар!"

    def heal(self):
        self.health += 1
        return f"{self.name} отдыхает"



baltazar = Hero("Balthazar", 5, 100, 10)
maria = Hero("Maria", 3, 80, 8 )


print(baltazar.greet())
print(baltazar.attack())
print(baltazar.strength)
print(baltazar.heal())
print(baltazar.health)

print(maria.greet())
print(maria.attack())
print(maria.strength)
print(maria.heal())
print(maria.health)
