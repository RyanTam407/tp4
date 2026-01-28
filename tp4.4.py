import random
from dataclasses import dataclass, field


@dataclass
class Caracteristiques:
    force: int = field(default_factory=lambda: random.randint(1, 20))
    dexterite: int = field(default_factory=lambda: random.randint(1, 20))
    constitution: int = field(default_factory=lambda: random.randint(1, 20))
    intelligence: int = field(default_factory=lambda: random.randint(1, 20))
    sagesse: int = field(default_factory=lambda: random.randint(1, 20))
    charisme: int = field(default_factory=lambda: random.randint(1, 20))


class Hero:
    def __init__(self, nom: str):
        self.nom = nom
        self.hp = random.randint(1, 10) + random.randint(1, 10)
        self.force_attaque = random.randint(1, 6)
        self.force_defense = random.randint(1, 6)
        self.stats = Caracteristiques()

    def faire_attaque(self) -> int:
        return random.randint(1, 6) + self.force_attaque

    def recevoir_dommages(self, quantite_dommage: int):
        self.hp -= max(0, quantite_dommage - self.force_defense)

    def est_vivant(self) -> bool:
        if self.hp > 0:
            print("vivant")
        else:
            print("mort")


thing = Hero("Ryan")
thing.recevoir_dommages(0)
thing.est_vivant()