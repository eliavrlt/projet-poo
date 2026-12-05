from typing import TYPE_CHECKING
from model.joueur import Joueur
from model.etablissement import Violet

if TYPE_CHECKING:
     from model.partie import Partie

# La classe IA hérite de Joueur et récupère automatiquement son constructeur.
# Ses choix aléatoires utilisent le générateur de Partie pour être reproductibles
# lorsqu'une même graine et les mêmes conditions de jeu sont utilisées.

class IA(Joueur):

    def lancer_de(self,partie:"Partie") -> int: #On ajoute partie pour accéder au générateur aléatoire de la partie
        """
        Détermine le nombre de dés que l'IA souhaite lancer.
        Avant la construction de la Gare, elle lance un seul dé.
        Après sa construction, elle choisit aléatoirement entre un et deux dés.
        """                                      
        if self.ville.monuments[0].construit: #verifie si Gare est deja construite
            return partie.choix_aleatoire([1, 2]) 
        else:
            return 1

    def choisir_joueur(self, partie: "Partie") -> Joueur:
        """
        Sélectionne au hasard un adversaire parmi les autres joueurs
        et retourne l'objet Joueur correspondant.
        """
        adversaires = []
    
        for joueur in partie._joueurs:
            if joueur != self:
                adversaires.append(joueur)

        return partie.choix_aleatoire(adversaires)
    
    def achat_cartes(self, partie: "Partie") -> str | None: #ici partie represente l'objet Partie transmis a l'IA 
        """
        Recherche les établissements disponibles et les monuments
        que l'IA peut payer, puis choisit au hasard une possibilité.
        L'IA peut également décider de ne rien acheter (None).
        """
        cartes_disponibles = []     #pour qu'elle puisse acceder a la reserve commune et consulter

        # On cherche les établissements que l'IA peut acheter
        for nom in partie._reserve._cartes:
            carte = partie._reserve._cartes[nom]["objet"]

            if partie._reserve.est_disponible(nom) and self.argent >= carte.cout:
                cartes_disponibles.append(nom)

        # On cherche les monuments que l'IA peut construire
        for monument in self.ville.monuments:
            if not monument.construit and self.argent >= monument.cout:
                cartes_disponibles.append(monument.nom)

        if cartes_disponibles:
            return partie.choix_aleatoire(cartes_disponibles + [None]) #selectionne un nom au hasard, on ajoute a la liste None:
        else:                                                          #cad choisir une carte a acheter ou decider de passer
            return None

    def souhaite_relancer(self,partie: "Partie") -> bool:
        """
        Détermine aléatoirement si l'IA souhaite relancer ses dés.
        Retourne True pour relancer et False pour conserver le résultat.
        """
        return partie.choix_aleatoire([True, False])

    def choisir_carte(self, partie: "Partie", joueur: Joueur):
        """
        Choisit au hasard un établissement échangeable dans la ville
        du joueur indiqué. Les établissements violets ne sont pas échangeables.
        Retourne l'objet Etablissement choisi, ou None si aucune carte
        n'est échangeable.
        """
        cartes = []

        for etablissement in joueur.ville.etablissements:
            if not isinstance(etablissement, Violet):
                cartes.append(etablissement)

        if cartes:
            return partie.choix_aleatoire(cartes)
        else:
            return None

    def souhaite_echanger(self,partie:"Partie")->bool:
        """
        Détermine aléatoirement si l'IA souhaite échanger une carte.
        Retourne True pour échanger et False pour rien échanger.
        """
        return partie.choix_aleatoire([True, False]) 

class IA_plus_cher(IA):
    """ cette ia est créée pour acheter les cartes les plus chères qu'elle peut 
    acheter en fonction de son argent mais ce n'est pas systématique (50/50) pour pouvoir 
    quand meme economiser pour les monuments et meme acheter des plus petites cartes sinon elle 
    risque de perdre """
    def achat_cartes(self, partie: "Partie") -> str | None:


        cartes = partie.cartes_achetables()

        if len(cartes) == 0:
            return None

        if self.argent >= 4 and partie.choix_aleatoire([True, False]): # ici est modélisé la proba 50/50

            carte_max = cartes[0]

            for carte in cartes:
                if carte.cout > carte_max.cout: #on compare le cout de la carte sélectionnée et dès qu'une carte coute plus elle est remplacée
                    carte_max = carte

            return carte_max.nom

        return super().achat_cartes(partie) #sinon on renvoie le choix aléatoire de la premiere ia