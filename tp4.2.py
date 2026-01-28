class Rectangle:
    def __init__(self, largeur, longueur):
        self.largeur = largeur
        self.longueur = longueur
        self.aire = 0

    def calcul_aire(self):
        self.aire = self.largeur * self.longueur

    def afficher_infos(self):
        print(f"Largeur : {self.largeur}")
        print(f"Longueur : {self.longueur}")
        print(f"Aire : {self.aire}")


rectangle1 = Rectangle(20, 4)
rectangle2 = Rectangle(10, 7)

rectangle1.calcul_aire()
rectangle2.calcul_aire()

rectangle1.afficher_infos()
rectangle2.afficher_infos()
