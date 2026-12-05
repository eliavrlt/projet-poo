from model.partie import Partie
from model.joueur import Joueur
from model.ville import Ville

elia = Joueur("Elia", 3, Ville())
ryma = Joueur("Ryma", 3, Ville())
traye = Joueur("Traye", 3, Ville())

partie = Partie([elia, ryma, traye], 50)

partie.jouer()
#partie.achat_cartes()