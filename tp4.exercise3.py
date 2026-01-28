"""
Ryan Tam 407
ce code crée des classes de stats random pour le héro et le kobold
et ensuite, les deux s'attaque en roulant un dé
il y a aussi un sac pour le hero
"""

import random
from enum import Enum
from dataclasses import dataclass


class Alignement(Enum):
    NON_DEFINI = 0
    LOYAL_BON = 1
    NEUTRE_BON = 2
    CHAOTIQUE_BON = 3
    LOYAL_NEUTRE = 4
    NEUTRE = 5
    CHAOTIQUE_NEUTRE = 6
    LOYAL_MAUVAIS = 7
    NEUTRE_MAUVAIS = 8
    CHAOTIQUE_MAUVAIS = 9


def rouler_stat():
    des = [random.randint(1, 6) for _ in range(4)]
    des.remove(min(des))
    return sum(des)


@dataclass
class Item:
    quantite: int
    nom: str


class Sac:
    def __init__(self):
        self.liste_items = []

    def ajouter_item(self, item: Item):
        for i in self.liste_items:
            if i.nom == item.nom:
                i.quantite += item.quantite
                return
        self.liste_items.append(item)

    def retirer_item(self, nom_item: str, quantite: int):
        for i in self.liste_items:
            if i.nom == nom_item:
                if quantite > i.quantite:
                    print(f"Erreur : quantité demandée ({quantite}) supérieure à celle disponible ({i.quantite}).")
                    return
                i.quantite -= quantite
                if i.quantite == 0:
                    self.liste_items.remove(i)
                return

        print(f"Erreur : l’item '{nom_item}' n’est pas dans le sac.")

    def voir_contenu(self):
        if not self.liste_items:
            print("Le sac est vide.")
        else:
            print("Contenu du sac :")
            for item in self.liste_items:
                print(f"- {item.nom} x{item.quantite}")


class NPC:
    def __init__(self, nom, race, espece, metier, alignement=Alignement.NON_DEFINI):
        self.nom = nom
        self.race = race
        self.espece = espece
        self.metier = metier
        self.alignement = alignement

        self.force = rouler_stat()
        self.agilite = rouler_stat()
        self.constitution = rouler_stat()
        self.intelligence = rouler_stat()
        self.sagesse = rouler_stat()
        self.charisme = rouler_stat()

        self.classe_armure = random.randint(1, 12)
        self.points_vie = random.randint(1, 20)

    def est_vivant(self):
        return self.points_vie > 0

    def afficher(self):
        print(f"{self.nom}")
        print(f"Race : {self.race}")
        print(f"Espèce : {self.espece}")
        print(f"Métier : {self.metier}")
        print(f"Alignement : {self.alignement.value}")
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
        super().__init__(nom, "Kobold", "Monstre", "Monstre", Alignement.CHAOTIQUE_MAUVAIS)

    def attaquer(self, cible):
        print(f"{self.nom} attaque {cible.nom}")
        jet = random.randint(1, 20)

        if jet == 20:
            print("coup critique !")
            dommage = random.randint(1, 8)
            cible.subir(dommage)

        elif jet == 1:
            print("coup raté.")

        else:
            if jet >= cible.classe_armure:
                print("coup réussi.")
                dommage = random.randint(1, 6)
                cible.subir(dommage)
            else:
                print("le coup ne touche pas.")

    def subir(self, dommage):
        self.points_vie -= dommage
        print(f"{self.nom} perd {dommage} PV. PV restants : {self.points_vie}")


class Hero(NPC):
    def __init__(self, nom, race="Humain", espece="Humanoïde", metier="Aventurier",
                 alignement=Alignement.LOYAL_BON):
        super().__init__(nom, race, espece, metier, alignement)
        self.sac = Sac()

    def attaquer(self, cible):
        print(f"{self.nom} attaque {cible.nom}")
        jet = random.randint(1, 20)
        print(f"Jet : {jet}")

        if jet == 20:
            print("coup critique !")
            dommage = random.randint(1, 8)
            cible.subir(dommage)

        elif jet == 1:
            print("coup raté.")

        else:
            if jet >= cible.classe_armure:
                print("coup réussi.")
                dommage = random.randint(1, 6)
                cible.subir(dommage)
            else:
                print("le coup ne touche pas.")

    def subir(self, dommage):
        self.points_vie -= dommage
        print(f"{self.nom} perd {dommage} PV. PV restants : {self.points_vie}")


heros = Hero("RYAN", "Humain", "Humanoïde", "Guerrier")
kobold = Kobold()

heros.afficher()
kobold.afficher()

print("\nCOMBAT\n")

heros.attaquer(kobold)

if kobold.est_vivant():
    kobold.attaquer(heros)

print("\nSAC\n")

heros.sac.ajouter_item(Item(2, "bandage"))
heros.sac.ajouter_item(Item(1, "bouclier"))
heros.sac.ajouter_item(Item(1, "bandage"))
heros.sac.voir_contenu()

heros.sac.retirer_item("bandage", 2)
heros.sac.voir_contenu()
