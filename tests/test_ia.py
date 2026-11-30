from model.joueur import Joueur
from model.ia import IA
from model.ville import Ville
from model.partie import Partie

joueur1 = Joueur("Ryma", 3, Ville())
joueur2 = IA("IA", 3, Ville())

partie = Partie([joueur1, joueur2])

partie.jouer()