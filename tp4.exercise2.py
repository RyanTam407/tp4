"""
Ryan Tam 407
ce code crée des classes de stats random pour le héro et le kobold
et ensuite, les deux s'attaque en roulant un dé
"""


import random


def rouler_stat():
    des = [random.randint(1, 6) for _ in range(4)]
    des.remove(min(des))
    return sum(des)


class NPC:
    def __init__(self, nom, race, espece, metier):
        self.nom = nom
        self.race = race
        self.espece = espece
        self.metier = metier

        self.force = rouler_stat()
        self.agilite = rouler_stat()
        self.constitution = rouler_stat()
        self.intelligence = rouler_stat()
        self.sagesse = rouler_stat()
        self.charisme = rouler_stat()

        self.classe_armure = random.randint(1, 12)
        self.points_vie = random.randint(1, 20)

    def afficher(self):
        print(f"{self.nom}")
        print(f"Race : {self.race}")
        print(f"Espèce : {self.espece}")
        print(f"Métier : {self.metier}")
        print(f"Force : {self.force}")
        print(f"Agilité : {self.agilite}")
        print(f"Constitution : {self.constitution}")
        print(f"Intelligence : {self.intelligence}")
        print(f"Sagesse : {self.sagesse}")
        print(f"Charisme : {self.charisme}")
        print(f"Classe d’armure : {self.classe_armure}")
        print(f"Points de vie : {self.points_vie}")


class Kobold(NPC):
    def __init__(self, nom="KOBOLD"):
        super().__init__(nom, "Kobold", "Monstre", "Monstre")

    def attaquer(self, cible):
        print(f"{self.nom} attaque {cible.nom}")
        jet = random.randint(1, 20)

        if jet == 20:
            print("coup critique")
            dommage = random.randint(1, 8)
            cible.subir(dommage)

        elif jet == 1:
            print("coup ratée")

        else:
            if jet >= cible.classe_armure:
                print("coup réussie")
                dommage = random.randint(1, 6)
                cible.subir(dommage)
            else:
                print("le coup ne touche pas")

    def subir(self, dommage):
        self.points_vie -= dommage
        print(f"{self.nom} perd {dommage} PV. PV restants : {self.points_vie}")


class Hero(NPC):
    def __init__(self, nom, race="Humain", espece="Humanoïde", metier="Aventurier"):
        super().__init__(nom, race, espece, metier)

    def attaquer(self, cible):
        print(f"{self.nom} attaque {cible.nom}")
        jet = random.randint(1, 20)
        print(f"Jet : {jet}")

        if jet == 20:
            print("coup critique")
            dommage = random.randint(1, 8)
            cible.subir(dommage)

        elif jet == 1:
            print("coup ratée")

        else:
            if jet >= cible.classe_armure:
                print("coup réussie")
                dommage = random.randint(1, 6)
                cible.subir(dommage)
            else:
                print("le coup ne touche pas")

    def subir(self, dommage):
        self.points_vie -= dommage
        print(f"{self.nom} perd {dommage} PV. PV restants : {self.points_vie}")


heros = Hero("RYAN", "Humain", "Humanoïde", "Guerrier")
kobold = Kobold()

heros.afficher()
kobold.afficher()

print("\nCOMBAT\n")

heros.attaquer(kobold)

if kobold.points_vie > 0:
    kobold.attaquer(heros)
