from model.monument import Monument
from model.etablissement import Etablissement, Stade, Chaine, Centre_daff
from model.initialisation import champ_ble, ferme, foret, verger, mine, boulangerie,superette, marche, cafe, fabrique, fromagerie, resto

class Reserve:
    def __init__(self):
        centre_daff=Centre_daff()
        stade=Stade()
        chaine=Chaine()
        self._cartes = {
            # Etablissements bleus
            "Champ de blé": {
                "objet": champ_ble,
                "quantite": 6
            },
            "Ferme": {
                "objet": ferme,
                "quantite": 6
            },
            "Forêt": {
                "objet": foret,
                "quantite": 6
            },
            "Verger": {
                "objet": verger,
                "quantite": 6
            },
            "Mine": {
                "objet": mine,
                "quantite": 6
            },

            # Etablissements verts
            "Boulangerie": {
                "objet": boulangerie,
                "quantite": 6
            },
            "Superette": {
                "objet": superette,
                "quantite": 6
            },
            "Fromagerie": {
                "objet": fromagerie,
                "quantite": 6
            },
            "Fabrique de meubles": {
                "objet": fabrique,
                "quantite": 6
            },
            "Marché de fruits et légumes": {
                "objet": marche,
                "quantite": 6
            },

            # Etablissements rouges
            "Café": {
                "objet": cafe,
                "quantite": 6
            },
            "Restaurant": {
                "objet": resto,
                "quantite": 6
            },

            # Etablissements violets
            "Stade": {
                "objet": stade,
                "quantite": 4
            },
            "Centre d'affaires": {
                "objet": centre_daff,
                "quantite": 4
            },
            "Chaîne de télévision": {
                "objet": chaine,
                "quantite": 4
            }
        }

    def est_disponible(self, nom:str)->bool:
        if nom in self._cartes and self._cartes[nom]["quantite"] > 0: 
            return True
        return False
        
    def prendre_carte(self, nom: str)-> Etablissement | None:
        if self.est_disponible(nom):
            self._cartes[nom]["quantite"] -= 1
            return self._cartes[nom]["objet"] # retire un exemplaire du stock et retourne l'objet correspondant
                                                # afin qu'il puisse être ajouté à la ville du joueur
        return None

    def afficher_cartes_disponibles(self)->None:
        print("\n--- Cartes disponibles dans la réserve ---")
        for nom, infos in self._cartes.items():
            if infos["quantite"] > 0:
                carte = infos["objet"] #on recupere l'objet etablissement
                print(f"{nom} | Prix : {carte.cout} pièces | Stock : {infos['quantite']}") #on recupere le prix et le quantite dispo