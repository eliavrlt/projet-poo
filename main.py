"""main.py : lance une partie de Miniville en mode texte (affichage ASCII).
Utilise Partie (le moteur) et Affichage (le texte).
Lancement : python main.py """

from model.partie import Partie
from model.joueur import Joueur
from model.ia import IA, IA_plus_cher, IA_Analytique
from model.ville import Ville
from model.affichage import Affichage

# Les types de joueurs proposés au lancement : numéro -> (description, classe)
# Pour proposer une nouvelle IA, il suffit d'ajouter une ligne ici.
TYPES_JOUEURS = {
    "0": ("Humain", Joueur),
    "1": ("IA aléatoire", IA),
    "2": ("IA qui préfère les cartes chères", IA_plus_cher),
    "3": ("IA analytique", IA_Analytique),
}


def demander_nombre_joueurs():
    """Demande le nombre de joueurs jusqu'à obtenir un nombre entre 2 et 4."""
    reponse = input("Combien de joueurs (2 à 4) ? ")
    while reponse not in ("2", "3", "4"):
        reponse = input("Réponse invalide. Tapez 2, 3 ou 4 : ")
    return int(reponse)


def demander_type_joueur():
    """Demande le type d'un joueur (humain ou une des IA) et renvoie sa classe."""
    print("Type de joueur :")
    for numero, (description, _) in TYPES_JOUEURS.items():
        print(f"  {numero} = {description}")
    reponse = input("Votre choix : ")
    while reponse not in TYPES_JOUEURS:
        reponse = input("Choix invalide. Réessayez : ")
    return TYPES_JOUEURS[reponse][1]


def creer_joueurs():
    """Demande le nombre de joueurs (2 à 4), leurs noms et leur type."""
    nb = demander_nombre_joueurs()
    joueurs = []
    for i in range(nb):
        nom = input(f"Nom du joueur {i + 1} : ")
        classe = demander_type_joueur()
        joueurs.append(classe(nom, 3, Ville()))   # 3 pièces au départ, une Ville pour chacun
    return joueurs


print("1. Nouvelle partie")
print("2. Reprendre une partie")

choix = input("Votre choix : ")

if choix == "2":
    try:
        partie = Partie.charger_partie()
    except FileNotFoundError:
        print("Aucune sauvegarde disponible.")
        partie = Partie(creer_joueurs())
else:
    partie = Partie(creer_joueurs())
affichage = Affichage()

while partie.gagnant is None:
    print(affichage.etat_joueurs(partie.joueurs, partie.indice_courant))
    joueur = partie.joueur_actuel                    # on note QUI joue avant que la main change
    print(affichage.texte_tour(joueur, "debut"))
    resultats, total = partie.tour_joueur()
    partie.sauvegarder() # point de sauvegarde

print(affichage.texte_tour(partie.gagnant, "victoire"))
