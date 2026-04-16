class Hero:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage

    def attack(self, other):
        other.hp -= self.damage
        print(f"{self.name} атакует {other.name} на {self.damage}")

    def is_alive(self):
        return self.hp > 0
    
hero1 = Hero("Richard", 100, 20)
hero2 = Hero("Kudaibergen", 100, 5)

hero1.attack(hero2)

print(hero2.damage)

print(hero2.is_alive())
    



