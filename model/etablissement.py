from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from model.joueur import Joueur
    from model.partie import Partie
    from model.banque import Banque

# Les affichages des événements (paiements, gains, échanges...)
# sont maintenant gérés par la classe Affichage pour centraliser les messages du jeu.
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

    @property
    def effet(self) -> int | str:
        return self._effet
  
# effets speciaux seulement pendant le tour du propriétaire
class Violet(Etablissement):
    def __init__(self, nb: tuple[int, ...],
                 nom: str, effet: int | str, cout: int):
        super().__init__(nb, nom, "violet", effet, cout)

    def est_active(self, resultat:int, mon_tour:bool):
        return resultat in self._nb and mon_tour

#les paiements entre les joueurs seulement pendant le tour du proprietaire
class Rouge(Etablissement):
    def __init__(self, nb: tuple[int, ...],
                 nom: str, effet: int, cout: int):
        super().__init__(nb, nom, "rouge", effet, cout)

    def est_active(self, resultat:int, mon_tour:bool):
        return resultat in self._nb and not mon_tour
    
    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        joueur_actuel = partie.joueur_actuel

        # On part de l'effet de base de la carte
        effet = self._effet

        # On ajoute le bonus du Centre commercial si le propriétaire le possède
        for monument in proprietaire.ville.monuments:
            if monument.nom == "Centre commercial":
                effet += monument.appliquer_effet(self) # on ajoute 1 à l'effet de la boulangerie par ex si le joueur a centre commercial
        
        # Le joueur actuel paie le propriétaire de la carte
        montant = joueur_actuel.payer(effet)
        proprietaire.recevoir_argent(montant)

        # Affichage du paiement
        if montant:
            partie._affichage.afficher_paiement(
                joueur_actuel, proprietaire, montant
            )

#revenus du joueur par la banque
class Vert(Etablissement):
    def __init__(self, nb: tuple[int, ...],
                 nom: str, effet: int, cout: int):
        super().__init__(nb, nom, "vert", effet, cout)

    def est_active(self, resultat:int, mon_tour:bool):
        return resultat in self._nb and mon_tour

    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        effet = self._effet
        # Ajout du bonus du Centre commercial
        for monument in proprietaire.ville.monuments:
            if monument.nom == "Centre commercial":
                effet += monument.appliquer_effet(self)
        
        montant = partie.banque.retirer(effet)
        proprietaire.recevoir_argent(montant)

        # Affichage du gain
        partie._affichage.afficher_gain(proprietaire, montant)

#revenus du joueur par la banque
class Bleu(Etablissement):
    def __init__(self, nb: tuple[int, ...],
                 nom: str, effet: int, cout: int):
        super().__init__(nb, nom, "bleu", effet, cout)

    def est_active(self, resultat:int, mon_tour:bool):
        return resultat in self._nb

    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        montant = partie.banque.retirer(self._effet)
        proprietaire.recevoir_argent(montant)

        partie._affichage.afficher_gain(proprietaire, montant)

#cartes violettes
class Stade(Violet):
    """permet de recevoir"""
    def __init__(self):
        super().__init__((6,), "Stade", 2, 6) # attention : 2 de la part de CHAQUE joueur

    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        for joueur in partie._joueurs:
            if joueur != proprietaire: #on selectionne donc tous les joueurs sauf le propriétaires
                montant = joueur.payer(self._effet)
                proprietaire.recevoir_argent(montant)
                if montant:
                    partie._affichage.afficher_paiement(
                        joueur, proprietaire, montant
                    )

class Centre_daff(Violet):
    def __init__(self):
        super().__init__((6,), "Centre d'affaires", "échanger un établissement", 8)
        
    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        """
        Permet au propriétaire du Centre d'affaires d'échanger
        un de ses établissements contre celui d'un adversaire.
        """
        if not partie.souhaite_echanger(proprietaire):
            return 
        
        adversaire = partie.choisir_joueur(proprietaire)
        carte1 = partie.choisir_carte(proprietaire, proprietaire) #sélectionne une carte dans la ville du propriétaire
        carte2 = partie.choisir_carte(adversaire, proprietaire) #sélectionne une carte dans la ville de l'adversaire

        if carte1 is not None and carte2 is not None: #on verifie que les cartes ont bien été selctionnées (au cas ou un joueur n'a que des cartes violettes)
            partie.echanger_carte(proprietaire, adversaire, carte1, carte2)

class Chaine(Violet):
    def __init__(self):
        super().__init__((6,), "Chaîne de Télévision", 5, 7)
        
    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        """permet au proprio de recevoir 5 pièces de la part du joueur de son choix"""
        adversaire = partie.choisir_joueur(proprietaire)
        montant = adversaire.payer(self._effet)
        proprietaire.recevoir_argent(montant)
        if montant:
            partie._affichage.afficher_paiement(
                adversaire, proprietaire, montant
            )

class Vert_Special(Vert):
    """ classe spéciale pour les cartes vertes n'ayant pas qu'un seul revenu"""
    def __init__(self, nb:tuple[int,...], nom:str, effet:int, cout:int, cartes_concernees:list[str]):
        super().__init__(nb, nom, effet, cout)
        self._cartes_concernees = cartes_concernees

    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        gain=0
        for etablissement in proprietaire.ville.etablissements:
            if etablissement.nom in self._cartes_concernees:
                gain+=self._effet
        montant = partie.banque.retirer(gain)
        proprietaire.recevoir_argent(montant)

        partie._affichage.afficher_gain(proprietaire, montant)

class Rose(Etablissement):
    """
    Création d'une nouvelle carte Rose.
    Elle s'active uniquement pendant le tour de son propriétaire
    et fait passer le tour du joueur suivant.
    """
    def __init__(self, nb: tuple[int, ...],
                 nom: str, effet: int | str, cout: int):
        super().__init__(nb, nom, "rose", effet, cout)

    def est_active(self, resultat:int, mon_tour:bool):
        return resultat in self._nb and mon_tour
        
    def appliquer_effet(self, partie: "Partie", proprietaire: "Joueur"):
        # Affiche le joueur dont le tour sera sauté à cause de la Station-service
        joueur_passe = partie._joueurs[
            (partie.indice_courant + 1) % len(partie._joueurs)
        ]

        partie._affichage.afficher_tour_passe(joueur_passe)
        partie.passer_tour_suivant()