import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from model.partie import Partie

class Interface:

    def __init__(self):
        pygame.init()
        self.fenetre = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("Minivilles")

        self.cartes = {
            # Établissements bleus
            "Champ de blé": pygame.image.load("images/champ.png"),
            "Ferme": pygame.image.load("images/ferme.png"),
            "Forêt": pygame.image.load("images/foret.png"),
            "Verger": pygame.image.load("images/verger.png"),
            "Mine": pygame.image.load("images/mine.png"),

            # Établissements verts
            "Boulangerie": pygame.image.load("images/boulangerie.png"),
            "Superette": pygame.image.load("images/superette.png"),
            "Fromagerie": pygame.image.load("images/fromagerie.png"),
            "Fabrique de meubles": pygame.image.load("images/fabrique.png"),
            "Marché de fruits et légumes": pygame.image.load("images/marche.png"),

            # Établissements rouges
            "Café": pygame.image.load("images/cafe.png"),
            "Restaurant": pygame.image.load("images/resto.png"),

            # Établissements violets
            "Stade": pygame.image.load("images/stade.png"),
            "Centre d'affaires": pygame.image.load("images/affaires.png"),
            "Chaîne de télévision": pygame.image.load("images/chaine.png"),

            # Monuments
            "Gare": pygame.image.load("images/gare0.png"),
            "Centre commercial": pygame.image.load("images/commercial0.png"),
            "Parc d'attractions": pygame.image.load("images/parc0.png"),
            "Tour radio": pygame.image.load("images/tour0.png")
        }

        for nom in self.cartes:
            self.cartes[nom] = pygame.transform.scale(
                self.cartes[nom], (140, 200)
            )

        self.des = []

        for i in range(1, 7):
            image = pygame.image.load(f"images/de{i}.png")
            image = pygame.transform.scale(image, (80, 80))
            self.des.append(image)

    def afficher(self, partie:"Partie"):
        pygame.event.pump()
        self.fenetre.fill((240, 240, 240))
        pygame.display.flip()

    def afficher_des(self, resultats):
        pygame.event.pump()

        for i in range(len(resultats)):
            valeur = resultats[i]
            self.fenetre.blit(self.des[valeur - 1], (20 + 100*i, 20))

        pygame.display.flip()

    def afficher_reserve(self, partie):
        pygame.event.pump()

        i = 0

        for nom in partie._reserve._cartes:
            if partie._reserve.est_disponible(nom):
                x = 20 + 150 * (i % 7)
                y = 130 + 210 * (i // 7)

                self.fenetre.blit(self.cartes[nom], (x, y))
                i += 1

        pygame.display.flip()

    def afficher_cartes_achetables(self, partie):
        pygame.event.pump()

        # Effacer les anciennes cartes sans effacer les dés
        pygame.draw.rect(self.fenetre, (240, 240, 240),
                        (0, 120, 1200, 680))

        cartes = partie.cartes_achetables()

        for i in range(len(cartes)):
            nom = cartes[i].nom

            x = 20 + 150 * (i % 7)
            y = 130 + 210 * (i // 7)

            self.fenetre.blit(self.cartes[nom], (x, y))

        pygame.display.flip()