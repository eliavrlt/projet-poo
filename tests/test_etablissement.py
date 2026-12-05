
from model.etablissement import Etablissement
from model.initialisation import (
    champ_ble, ferme, foret, verger, mine,
    boulangerie, superette, fromagerie, fabrique, marche,
    cafe, resto, stade, centre_daff, chaine, station_service
)
from model.partie import Partie
from model.joueur import Joueur
from model.ville import Ville


# Création des joueurs et de la partie
ville1 = Ville()
ryma = Joueur("Ryma", 3, ville1)

ville2 = Ville()
elia = Joueur("Elia", 3, ville2)

ville3 = Ville()
traye = Joueur("Traye", 3, ville3)

partie = Partie([ryma, elia, traye], 50)


# TEST 1 : Vérifier les caractéristiques des établissements
print(champ_ble.nom, champ_ble.type, champ_ble.cout)
print(boulangerie.nom, boulangerie.type, boulangerie.cout)
print(cafe.nom, cafe.type, cafe.cout)

# TEST 2 : Établissement bleu
argent_avant = ryma.argent
champ_ble.appliquer_effet(ryma, partie._banque)
print("Argent avant :", argent_avant)
print("Argent après :", ryma.argent)

# TEST 3 : Établissement vert
argent_avant = ryma.argent
boulangerie.appliquer_effet(ryma, partie._banque)
print("Argent avant :", argent_avant)
print("Argent après :", ryma.argent)

# TEST 4 : Établissement vert spécial
ryma.ville.ajouter_carte(ferme)
argent_avant = ryma.argent
fromagerie.appliquer_effet(ryma, partie._banque)

print("Argent avant :", argent_avant)
print("Argent après :", ryma.argent)

# TEST 5 : Établissement rouge
argent_ryma_avant = ryma.argent
argent_elia_avant = elia.argent

cafe.appliquer_effet(ryma, elia)

print("Argent de Ryma avant :", argent_ryma_avant)
print("Argent de Ryma après :", ryma.argent)
print("Argent d'Elia avant :", argent_elia_avant)
print("Argent d'Elia après :", elia.argent)

# TEST 6 : Établissement rose
print("Avant activation :", partie._passer_tour)
station_service.appliquer_effet(partie)
print("Après activation :", partie._passer_tour)

# TEST 7 : Établissement violets
print("Stade :", stade.nom, stade.type, stade.cout)
print("Centre d'affaires :", centre_daff.nom, centre_daff.type, centre_daff.cout)
print("Chaîne de télévision :", chaine.nom, chaine.type, chaine.cout)

print("Stade activé :", stade.est_active(6, True))
print("Stade non activé :", stade.est_active(5, True))
print("Stade hors du tour du propriétaire :", stade.est_active(6, False))

# TEST 8 : Effet du Stade
argent_ryma_avant = ryma.argent
argent_elia_avant = elia.argent
argent_traye_avant = traye.argent

stade.appliquer_effet(partie, ryma)

print("Argent de Ryma avant :", argent_ryma_avant)
print("Argent de Ryma après :", ryma.argent)
print("Argent d'Elia avant :", argent_elia_avant)
print("Argent d'Elia après :", elia.argent)
print("Argent de Traye avant :", argent_traye_avant)
print("Argent de Traye après :", traye.argent)
# Ca marche

# TEST 9 : Effet de la Chaîne de télévision
"""
Echanger avec un joueur un etablissement 
mais pas de type violet
"""
argent_ryma_avant = ryma.argent
argent_elia_avant = elia.argent

chaine.appliquer_effet(partie, ryma)

print("Argent de Ryma avant :", argent_ryma_avant)
print("Argent de Ryma après :", ryma.argent)
print("Argent d'Elia avant :", argent_elia_avant)
print("Argent d'Elia après :", elia.argent)