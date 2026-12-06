from typing import TYPE_CHECKING
from model.etablissement import Etablissement

if TYPE_CHECKING:
    from model.partie import Partie
    from model.joueur import Joueur

class Monument:
    def __init__(self, nom: str, cout: int, effet:str)->None:
        self._nom = nom
        self._cout = cout
        self._effet=effet
        self._construit = False #car le joueur ne possede pas encore ce monument
    
    @property
    def nom(self)->str:
        return self._nom

    @property
    def cout(self)->int:
        return self._cout

    @property
    def construit(self)->bool:
        return self._construit
    @property
    def effet(self)->str:
        return self._effet

    def construire(self)->None: #pour changer son etat
        self._construit = True


class Gare(Monument):
    def __init__(self):
        super().__init__("Gare", 4, "permet de lancer 1 ou 2 dés")

    def appliquer_effet(self):
        if self.construit:
            choix=input("Lancer 1 ou 2 dés?")
            while choix not in ("1", "2"):
                choix=input("invalide:")
            return int(choix) #on transforme le str en int
        return 1
    

class Centre_commercial(Monument):
    """permet au joueur d'augmenter ses revenus d'une pièce pour chaque boulangerie, superette, café et restaurant possédé"""
    def __init__(self):
        super().__init__("Centre commercial", 10, "+1 pour chaque carte verte normale")

    def appliquer_effet(self, carte: "Etablissement") -> int:
        if self.construit:
            if carte.nom in ("Boulangerie", "Superette", "Restaurant", "Café"):
                return 1

        return 0

class Parc_attraction(Monument):
    """permet au joueur de rejouer lorsqu'il obtient un double si sa carte est construite"""
    def __init__(self):
        super().__init__("Parc d'attractions", 16, "rejouer si dés double")

    def rejouer(self, resultat):
        return (self.construit
                and len(resultat) == 2
                and resultat[0] == resultat[1])

class Tour_radio(Monument):
    """permet au joueur de relancer ses dés une fois par tour mais remplace le précédent"""
    def __init__(self):
        super().__init__("Tour radio", 22, "possibilité de relancer")

    def appliquer_effet(self, partie: "Partie", resultats: list[int], souhaite_relancer: bool)->list[int]:
        if self.construit and souhaite_relancer:
            return partie.lancer_des(len(resultats))
        return resultats