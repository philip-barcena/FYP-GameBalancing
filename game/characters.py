
class Character:
    def __init__(self, name, health, damage, defence):
        self.name = name
        self.max_health = health
        self.health = health
        self.damage = damage
        self.defence = defence

    def attack(self, opponent):
        damage_dealt = max(1, self.damage - opponent.defence)
        opponent.health -= damage_dealt
        return damage_dealt

    def is_alive(self):
        return self.health > 0

    def reset(self):
        self.health = self.max_health
