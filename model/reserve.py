from model.initialisation import cartes
from model.etablissement import Etablissement

class Reserve:
    """
    Gère les cartes disponibles dans la réserve ainsi que leurs quantités.
    """
    def __init__(self):
        """
        Initialise la réserve à partir de la liste des cartes définies
        dans initialisation.py, avec une quantité initiale selon leur type.
        """
        self._cartes = {}
        
        for carte in cartes:
            quantite = 4 if carte.type == "violet" else 6

            self._cartes[carte.nom] = {
                "objet": carte,
                "quantite": quantite
            }

    def est_disponible(self, nom:str)->bool:
        """
        Vérifie si une carte existe dans la réserve et si son stock est supérieur à zéro.
        """
        if nom in self._cartes and self._cartes[nom]["quantite"] > 0: 
            return True
        return False
        
    def prendre_carte(self, nom: str)-> Etablissement | None:
        """
        Retire un exemplaire du stock d'une carte et retourne son objet,
        afin qu'il puisse être ajouté à la ville du joueur.
        Retourne None si la carte n'est pas disponible.
        """
        if self.est_disponible(nom):
            self._cartes[nom]["quantite"] -= 1
            return self._cartes[nom]["objet"] 
        return None

    def afficher_cartes_disponibles(self)->None:
        """
        Affiche les cartes dont le stock est supérieur à zéro,
        avec leur prix et leur quantité restante.
        """
        print("\n--- Cartes disponibles dans la réserve ---")
        for nom, infos in self._cartes.items():
            if infos["quantite"] > 0:
                carte = infos["objet"] #on recupere l'objet etablissement
                print(f"{nom} | Prix : {carte.cout} pièces | Stock : {infos['quantite']}") #on recupere le prix et le quantite dispo