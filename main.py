"""main.py : lance une partie de Miniville en mode texte (affichage ASCII).
Utilise Partie (le moteur) et Affichage (le texte).
Lancement : python main.py """

from model.partie import Partie
from model.joueur import Joueur
from model.ia import IA, IA_plus_cher
from model.ville import Ville                      
from model.affichage import Affichage


def creer_joueurs():
    """Demande le nombre de joueurs (2 à 4) et leurs noms."""
    nb = int(input("Combien de joueurs (2 à 4) ? "))
    joueurs = []
    for i in range(nb):
        nom = input(f"Nom du joueur {i + 1} : ")
        est_ia = input("Ce joueur est-il une IA ? (1 = Oui, 0 = Non) : ") == "1"
        if est_ia:
            joueurs.append(IA(nom, 3, Ville()))         # l'IA hérite du constructeur de Joueur
        else:
            joueurs.append(Joueur(nom, 3, Ville()))     # 3 pièces au départ, une Ville pour chacun
    return joueurs

partie = Partie(creer_joueurs())
affichage = Affichage()

while partie.gagnant is None:
    print(affichage.etat_joueurs(partie.joueurs, partie.indice_courant))
    joueur = partie.joueur_actuel                   # on note QUI joue avant que la main change
    print(affichage.texte_tour(joueur, "debut"))
    resultats, total = partie.tour_joueur()
#   print(affichage.texte_lancer(joueur, resultats)) # desactiver : car déjà ecrit directement dans Partie, sinon ça créerait un doublon de phrase
#   print(affichage.dessin_des(resultats))           # desactiver : car déjà ecrit directement dans Partie, sinon ça créerait un doublon de phrase

print(affichage.texte_tour(partie.gagnant, "victoire"))        
