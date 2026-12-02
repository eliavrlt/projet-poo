from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from model.joueur import Joueur
    from model.partie import Partie

# les differentes cartes
class Etablissement:
    def __init__(self, nb: tuple[int, ...],
                 nom: str, type: str, effet: int | str, cout: int):

        if not all(1 <= n <= 12 for n in nb):
            raise ValueError("Les valeurs doivent être entre 1 et 12")

        self._nb = nb
        self._nom = nom
        self._type = type
        self._effet = effet
        self._cout = cout

    @property
    def cout(self)->int:
        return self._cout

    @property
    def nom(self)->str:
        return self._nom

    @property
    def type(self)->str:
        return self._type
  

class Violet(Etablissement):
    def __init__(self, nb: tuple[int, ...],
                 nom: str, effet: int | str, cout: int):
        super().__init__(nb, nom, "violet", effet, cout)

    def est_active(self, resultat, mon_tour):
        return resultat in self._nb and mon_tour

#les paiements entre les joueurs
class Rouge(Etablissement):
    def __init__(self, nb: tuple[int, ...],
                 nom: str, effet: int, cout: int):
        super().__init__(nb, nom, "rouge", effet, cout)

    def est_active(self, resultat, mon_tour):
        return resultat in self._nb and not mon_tour
    
    def appliquer_effet(self, proprietaire: "Joueur", joueur_actuel: "Joueur"):
        montant = joueur_actuel.payer(self._effet)
        proprietaire.recevoir_argent(montant)

#revenus du joueur par la banque
class Vert(Etablissement):
    def __init__(self, nb: tuple[int, ...],
                 nom: str, effet: int, cout: int):
        super().__init__(nb, nom, "vert", effet, cout)

    def est_active(self, resultat, mon_tour):
        return resultat in self._nb and mon_tour

    def appliquer_effet(self, proprietaire: "Joueur"):
        proprietaire.recevoir_argent(self._effet)

#revenus du joueur par la banque
class Bleu(Etablissement):
    def __init__(self, nb: tuple[int, ...],
                 nom: str, effet: int, cout: int):
        super().__init__(nb, nom, "bleu", effet, cout)

    def est_active(self, resultat, mon_tour):
            return resultat in self._nb

    def appliquer_effet(self, proprietaire: "Joueur"):
        proprietaire.recevoir_argent(self._effet)

    #cartes violettes
class Stade(Violet):
    def __init__(self):
        super().__init__((6,), "Stade", 2, 6) # attention : 2 de la part de CHAQUE joueur

    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        for joueur in partie._joueurs:
            if joueur != proprietaire: #on selectionne donc tous les joueurs sauf le propriétaires
                montant = joueur.payer(self._effet)
                proprietaire.recevoir_argent(montant)

class Centre_daff(Violet):
    def __init__(self):
        super().__init__((6,), "Centre d'affaires", "échanger un établissement", 8)
        
    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        """
        Permet au propriétaire du Centre d'affaires d'échanger
        un de ses établissements contre celui d'un adversaire.
        """
        adversaire = partie.choisir_joueur(proprietaire)
        carte1 = partie.choisir_carte(proprietaire, proprietaire) #sélectionne une carte dans la ville du propriétaire
        carte2 = partie.choisir_carte(adversaire, proprietaire) #sélectionne une carte dans la ville de l'adversaire

        if carte1 is not None and carte2 is not None: #on verifie que les cartes ont bien été selctionnées (au cas ou un joueur n'a que des cartes violettes)
            partie.echanger_carte(proprietaire, adversaire, carte1, carte2)

class Chaine(Violet):
    def __init__(self):
        super().__init__((6,), "Chaîne de Télévision", 5, 7)
        
    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        adversaire = partie.choisir_joueur(proprietaire)
        montant = adversaire.payer(self._effet)
        proprietaire.recevoir_argent(montant)

class Fabrique(Vert):
    def __init__(self):
        super().__init__((8,0),"Fabrique de meubles", 3, 3)

    def appliquer_effet(self):
        pass

class Fromagerie(Vert):
    def __init__(self):
        super().__init__((7,0), "Fromagerie", 3,5)

    def appliquer_effet(self, proprietaire:"Joueur"):
        pass

class Marche(Vert):
    def __init__(self):
        super().__init__((11,12), "Marché de fruits et légumes", 2, 2)

    def appliquer_effet(self, proprietaire:"Joueur"):
        pass
