from math import pi


class Cercle:
    def __init__(self, rayon):
        self.rayon = rayon
        self.aire = 0
        self.circonference = 0

    def calcul_aire(self):
        self.aire = pi * (self.rayon ** 2)

    def calcul_circonference(self):
        self.circonference = 2 * pi * self.rayon

    def infos(self):
        print("Aire :", round(self.aire, 2))
        print("Circonférence :", round(self.circonference, 2))


cercle1 = Cercle(25)
cercle2 = Cercle(35)

cercle1.calcul_circonference()
cercle2.calcul_circonference()

cercle1.calcul_aire()
cercle2.calcul_aire()

cercle1.infos()
cercle2.infos()
