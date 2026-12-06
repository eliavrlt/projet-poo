import random
import pickle
from model.monument import Monument, Tour_radio, Parc_attraction, Gare
from model.etablissement import Etablissement, Rouge, Violet, Bleu, Vert, Rose
from typing import TYPE_CHECKING
from model.reserve import Reserve
from model.ia import IA
from model.affichage import Affichage
from model.banque import Banque

if TYPE_CHECKING:
    from model.joueur import Joueur


class Partie:
    def __init__(self, joueurs:list["Joueur"], graine=None):
        if len(joueurs) < 2 or len(joueurs) > 4:
            raise ValueError("Une partie doit comporter entre 2 et 4 joueurs")
        self._joueurs = joueurs
        self._rng = random.Random(graine) 
        self._reserve=Reserve()
        self._indice_courant = 0
        self._gagnant=None
        self._affichage = Affichage()
        self._passer_tour = False
        self._banque = Banque()

        for joueur in self._joueurs:
            self._banque.retirer(joueur.argent) #pour chaque joueur ajouté dans la liste on retire 3 pieces de la banque

    @property
    def banque(self):
        return self._banque

    @property
    def joueurs(self):
        return self._joueurs

    @property
    def indice_courant(self)->int:
        return self._indice_courant

    @property  
    def joueur_actuel(self) -> "Joueur":
        return self._joueurs[self._indice_courant]

    @property
    def gagnant(self):
        return self._gagnant    

#prendre en compte : 1 tour par joueur avant que qqn ait "Gare", paiement avant revenu, 

    def lancer_des(self, nb_des):
        """Lance nb_des dés et renvoie la liste des résultats."""
        resultats = []
        for _ in range(nb_des):
            de = self._rng.randint(1, 6) 
            resultats.append(de)
        return resultats 

    def choix_aleatoire(self, choix_possibles:list)->object:# car la fonction peut renvoyer différents types d'objets selon ce qu'on lui donne.
        """Choisit un élément au hasard avec le générateur de la partie."""
        return self._rng.choice(choix_possibles)

    def tour_joueur(self):     # relancer : simule le choix du joueur de relancer ses dés. Cette option n'a d'effet que si le joueur possède la Tour radio (règle du livret : "une fois par tour, vous pouvez choisir de relancer vos dés")
        """Déroule un tour complet du joueur courant."""
        joueur = self.joueur_actuel

        #cas 1 : IA
        if isinstance(joueur, IA):
            nb_des = joueur.lancer_de(self) #appelle lancer_de() de la classe IA

        #cas 2 : humain 
        else:
            nb_des = 1

            for monument in joueur.ville.monuments:
                if isinstance(monument, Gare):
                    nb_des = monument.appliquer_effet()

        resultats = self.lancer_des(nb_des)
           
        for monument in joueur.ville.monuments: #plutot que de definir l'effet de tour radio ici j'ai def dans sa classe (+logique)
            if isinstance(monument, Tour_radio) and monument.construit:
                resultats = monument.appliquer_effet(self, resultats, self.souhaite_relancer())

        rejoue = False

        for monument in self.joueur_actuel.ville.monuments:
            if isinstance(monument, Parc_attraction):
                rejoue = monument.rejouer(resultats)        
        
        total = sum(resultats)      # additionner les dés avec sum(...)

        print(self._affichage.texte_lancer(self.joueur_actuel, resultats))

        print(self._affichage.dessin_des(resultats))

        self.paiement_rouges(total)
        self.revenu(total)
        self.paiement_violets(total)
        self.activation_roses(total)

        print("Argent disponible :", self.joueur_actuel.argent)
        print()
        print("\n".join(self._affichage.bloc_ville(joueur)))
        print()

        # Choix d'achat : seulement pour un joueur humain
        if not isinstance(joueur, IA):
            print()
            print(self._affichage.texte_choix_achat(self._reserve, joueur))
            print()

        achete = self.achat_cartes()

        # Après un achat : on montre seulement la ville du joueur
        if achete:
            print()
            print("\n".join(self._affichage.bloc_ville(joueur)))
            print()
        if self.victoire() :        # Victoire : on vérifie AVANT de passer la main (victoire lit le joueur actuel)
            self._gagnant = self.joueur_actuel
            return resultats, total

        # Fin du tour : on montre toutes les villes côte à côte
        print()
        print(self._affichage.texte_villes(self._joueurs))
        print()
        
        if not rejoue:
            self.joueur_suivant()
        else:
            print(self._affichage.texte_tour(
                self.joueur_actuel, "rejoue"
            ))

        return resultats, total

    def passer_tour_suivant(self):
        self._passer_tour = True

    def joueur_suivant(self):
    # Passe au joueur suivant, ou saute son tour si une carte Rose est activée.
    #Passe la main au joueur suivant (sens horaire). Convention du projet : l'ordre de la liste self.joueurs est l'ordre des joueurs autour de la table, dans le sens horaire. Passer au joueur d'indice + 1 revient donc à passer au joueur suivant dans le sens horaire, comme l'impose la règle du jeu
        if self._passer_tour:
            self._indice_courant = (self._indice_courant + 2) % len(self._joueurs)
            self._passer_tour = False
        else:
            self._indice_courant = (self._indice_courant + 1) % len(self._joueurs) # L'opérateur % (modulo) donne le reste de la division par le nombre de joueurs : il ramène l'indice à 0 après le dernier joueur, ce qui fait boucler le tour.

    def jouer(self):
        """Fait jouer des tours jusqu'à ce qu'un joueur gagne."""

        while self.gagnant is None:
            # Fait jouer des tours jusqu'à ce qu'un joueur gagne
            print("\n" + self._affichage.titre(f"===== Tour de {self.joueur_actuel.nom} ====="))

            self.tour_joueur()

        print("\n" + self._affichage.titre(f"{self._gagnant.nom} a gagné la partie !"))
        
        return self._gagnant


    #cartes rouges (paiement joueur actuel vers les autres)
    def paiement_rouges(self, resultat:int):
        n = len(self._joueurs)

        for i in range(1, n):
            indice = (self._indice_courant - i) % n #sens antihoraire, on retire 1 pour partir dans l'autre sens
            adversaire = self._joueurs[indice]

            for etablissement in adversaire.ville.etablissements:
                if isinstance(etablissement, Rouge) and etablissement.est_active(resultat, False): #isinstance sert à verifier qu'un objet appartient à une certaine classe
                    etablissement.appliquer_effet(self, adversaire)

    #chaine de tele ou stade (paiement des autres vers le joueur actuel)
    def paiement_violets(self, resultat:int):     
        for etablissement in self.joueur_actuel.ville.etablissements.copy():
            if isinstance(etablissement, Violet) and etablissement.est_active(resultat, True): #on rajoute copy() parce que si le centre d'affaire echange une carte, on peut rater l'activation de Stade ou Chaine si elles sont echangées
                etablissement.appliquer_effet(self, self.joueur_actuel)

    def activation_roses(self,resultat:int):
        """
        Vérifie si une carte Rose du joueur actuel est activée
        et applique son effet en faisant passer le tour du joueur suivant.
        """
        for carte in self.joueur_actuel.ville.etablissements:
            if isinstance(carte,Rose) and carte.est_active(resultat,True):
                carte.appliquer_effet(self, self.joueur_actuel)

    def revenu(self, resultat: int):

        for joueur in self._joueurs:
            mon_tour = (joueur == self.joueur_actuel)

            for etablissement in joueur.ville.etablissements:
                if isinstance(etablissement, Vert) or isinstance(etablissement, Bleu):
                    if etablissement.est_active(resultat, mon_tour):
                        etablissement.appliquer_effet(self, joueur)

    def souhaite_relancer(self) -> bool:
        joueur = self.joueur_actuel

        if isinstance(joueur, IA):
            return joueur.souhaite_relancer(self)
        
        reponse = input("Souhaitez-vous relancer et supprimer votre ancien jet ? (1 = Oui, 0 = Non) : ")

        while reponse not in ["0", "1"]:
            reponse = input("Réponse invalide. Tapez 1 pour Oui ou 0 pour Non : ")

        return reponse == "1"

    def souhaite_acheter(self) -> bool:
        reponse = input("Souhaitez-vous acheter ou construire une carte ? (1 = Oui, 0 = Non) : ")

        while reponse not in ["0", "1"]:
            reponse = input("Réponse invalide. Tapez 1 pour Oui ou 0 pour Non : ")

        return reponse == "1"
        
    def achat_cartes(self):

        joueur = self.joueur_actuel

        #cas 1 : IA
        if isinstance(joueur, IA):
            nom = joueur.achat_cartes(self)  # On appelle achat_cartes() de la classe IA

            if nom is None:
                print("L'IA passe son achat.")
                return False

            print(f"L'IA souhaite acheter : {nom}")

        #cas 2:
        else:
            if not self.souhaite_acheter(): # on demande si le joueur veut acheter
                return False
            
            cartes = self.cartes_achetables()

            if len(cartes) == 0:
                print("Vous ne pouvez acheter aucune carte.")
                return False

            print("\n" + self._affichage.section("--- Cartes que vous pouvez acheter ---"))

            for carte in cartes:
                print(f"{carte.nom} | Prix : {carte.cout} pièces| effet : {carte.effet}")

            nom = input("Quelle carte souhaitez-vous acheter ? ") #on va devoir faire attention à l'orthographe!!
            while nom not in [carte.nom for carte in cartes]:
                nom = input("Réponse invalide. Réessayez : ")

        #cas1 :Etablissemnt
        if nom in self._reserve._cartes: # verifie si c'est un établissement
            if not self._reserve.est_disponible(nom):
                print("Cette carte n'est plus disponible.")
                return False     
            
            carte = self._reserve._cartes[nom]["objet"] # ici j'ai recupere l'objet 
                                                       #pour pouvoir acceder au cout de la carte
            # Vérifier si le joueur possède déjà cet établissement violet
            if isinstance(carte, Violet):
                for etablissement in joueur.ville.etablissements:
                    if etablissement.nom == carte.nom:
                        print("Vous possédez déjà cet établissement violet.")
                        return False
            prix = carte.cout

            if self.joueur_actuel.argent >= prix:
                self.joueur_actuel.payer(prix)
                self._banque.ajouter(prix)
                carte = self._reserve.prendre_carte(nom)
                self.joueur_actuel.ville.ajouter_carte(carte)
                print(f"{joueur.nom} achète l'établissement : {nom} !")
                return True 
            
            print("Vous n'avez pas assez d'argent pour cet achat.")
            return False

        # Cas 2: monument
        else:
            for monument in self.joueur_actuel.ville.monuments:

                if monument.nom == nom:

                    if monument.construit:
                        print("Monument déjà construit")
                        return False

                    if self.joueur_actuel.argent >= monument.cout:
                        self.joueur_actuel.payer(monument.cout)
                        self._banque.ajouter(monument.cout)
                        monument.construire()
                        print(f"{joueur.nom} construit le monument : {monument.nom} !")
                        return True

                    print("Vous n'avez pas assez d'argent pour construire ce monument.")
                    return False

            print("Ce monument n'existe pas.")
            return False

    def souhaite_echanger(self, decideur: "Joueur") -> bool:
        if isinstance(decideur, IA):
            return decideur.souhaite_echanger(self)
        
        reponse = input("Souhaitez-vous échanger une carte ? (1 = Oui, 0 = Non) : ")
        
        while reponse not in ["0", "1"]:
            reponse = input("Réponse invalide. Tapez 1 pour Oui ou 0 pour Non : ")
        
        return reponse == "1"

    def choisir_carte(self, proprietaire: "Joueur", decideur: "Joueur") -> Etablissement | None:
        """
        Permet au décideur de choisir un établissement échangeable
        dans la ville du joueur indiqué.
        L'IA choisit automatiquement, tandis que le joueur humain
        effectue son choix au clavier.
        """
        cartes = []

        for etablissement in proprietaire.ville.etablissements:
            if not isinstance(etablissement, Violet):
                cartes.append(etablissement)

        if len(cartes) == 0:
            print("Aucune carte échangeable.")
            return None
        
        if isinstance(decideur, IA):
            return decideur.choisir_carte(self, proprietaire)

        print(f"\nChoisissez un établissement dans la ville de {proprietaire.nom} :")

        for i in range(len(cartes)):
            print(i + 1, cartes[i].nom)

        choix = input("Choisissez une carte : ")

        while not choix.isdigit() or int(choix) < 1 or int(choix) > len(cartes):
            choix = input("Choix invalide. Réessayez : ")

        return cartes[int(choix) - 1]

    def choisir_joueur(self, decideur: "Joueur") -> "Joueur":      
        #cas1: IA
        if isinstance(decideur, IA):
            return decideur.choisir_joueur(self) #on appelle choisir_joueur() de la classe IA retourne directement l'adversaire
        
        #cas2: humain
        else:
            adversaires = []
        
            for joueur in self._joueurs:
                if joueur != decideur:
                    adversaires.append(joueur) #on recupere la liste des adversaires
        
            for i in range(len(adversaires)):
                print(i + 1, adversaires[i].nom)#on affiche les adversaires numerotes avec leurs noms, i+1 juste pour commencer a compter a partir de 1
                
            choix = input("Choisissez un adversaire : ")
            while not choix.isdigit() or int(choix)<1 or int(choix)>len(adversaires):#.isdigit permet de verifier entier>0
                choix = input("Choix invalide. Réessayez : ")
        
            return adversaires[int(choix) - 1] #-1 car les indices commencent a 0 et int() car choix est str

    def echanger_carte(self, joueur1: "Joueur", joueur2:"Joueur", carte1:"Etablissement", carte2:"Etablissement"):
        # liste etablissement et monument avant echange
        avant1 = self._affichage.bloc_ville(joueur1, " (avant)")
        avant2 = self._affichage.bloc_ville(joueur2, " (avant)")

        joueur1.ville.retirer_carte(carte1)
        joueur2.ville.retirer_carte(carte2)

        joueur1.ville.ajouter_carte(carte2)
        joueur2.ville.ajouter_carte(carte1)

        # liste etablissement et monument apres echange
        apres1 = self._affichage.bloc_ville(joueur1, " (après)")
        apres2 = self._affichage.bloc_ville(joueur2, " (après)")

        print(f"\n{joueur1.nom} donne {carte1.nom} et reçoit {carte2.nom} de {joueur2.nom}")
        print(self._affichage.colonnes([avant1, avant2, apres1, apres2]))
        print()
        
    def cartes_achetables(self):
        cartes = []
        joueur = self.joueur_actuel

        # Les établissements
        for nom in self._reserve._cartes:
            carte = self._reserve._cartes[nom]["objet"]
            if self._reserve.est_disponible(nom) and joueur._argent >= carte._cout:
                if isinstance(carte, Violet):
                    deja_possedee = False

                    for etablissement in joueur.ville.etablissements:
                        if etablissement.nom == carte.nom:
                            deja_possedee = True

                    if deja_possedee:
                        continue

                cartes.append(carte)
        # Les monuments
        for nom in joueur.ville.monuments:
            if not nom.construit and joueur._argent >= nom._cout:
                cartes.append(nom)

        return cartes

    def victoire(self) -> bool:
        """Renvoie True si le joueur actuel a construit ses 4 monuments."""
        for monument in self.joueur_actuel.ville.monuments:
            if not monument.construit:     # un seul monument non construit suffit : pas gagné
                return False
        return True

    def sauvegarder(self):
        with open("sauvegarde.pkl", "wb") as fichier:
                  pickle.dump(self, fichier)
        print("partie sauvegardée")

    @staticmethod
    def charger_partie():
        with open("sauvegarde.pkl", "rb") as fichier:
            partie = pickle.load(fichier)

        return partie
