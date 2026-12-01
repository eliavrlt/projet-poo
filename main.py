"""main.py : lance une partie de Miniville en mode texte (affichage ASCII).
Utilise Partie (le moteur) et Affichage (le texte).
Lancement : python main.py """

from partie import Partie
from joueur import Joueur
from ville import Ville                      
from affichage import Affichage


def creer_joueurs():
    """Demande le nombre de joueurs (2 à 4) et leurs noms."""
    nb = int(input("Combien de joueurs (2 à 4) ? "))
    joueurs = []
    for i in range(nb):
        nom = input(f"Nom du joueur {i + 1} : ")
        joueurs.append(Joueur(nom, 3, Ville()))     # 3 pièces au départ, une Ville pour chacun
    return joueurs

partie = Partie(creer_joueurs())
affichage = Affichage()

while partie.gagnant is None:
    print(affichage.etat_joueurs(partie.joueurs, partie.indice_courant))
    joueur = partie.joueur_actuel                   # on note QUI joue avant que la main change
    print(affichage.texte_tour(joueur, "debut"))
    resultats, total = partie.tour_joueur()
    print(affichage.texte_lancer(joueur, resultats))
    print(affichage.dessin_des(resultats))

print(affichage.texte_tour(partie.gagnant, "victoire"))        
