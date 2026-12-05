
from model.initialisation import (
    champ_ble, ferme, boulangerie, fromagerie, cafe,
    stade, centre_daff, chaine, station_service
)
from model.partie import Partie
from model.joueur import Joueur
from model.ville import Ville


# Création des joueurs et de la partie
ryma = Joueur("Ryma", 3, Ville())
elia = Joueur("Elia", 3, Ville())
traye = Joueur("Traye", 3, Ville())

partie = Partie([ryma, elia, traye], 50)

# TEST 1 : Caractéristiques des établissements
assert (champ_ble.nom, champ_ble.type, champ_ble.cout) == ("Champ de blé", "bleu", 1)
assert (boulangerie.nom, boulangerie.type, boulangerie.cout) == ("Boulangerie", "vert", 1)
assert (cafe.nom, cafe.type, cafe.cout) == ("Café", "rouge", 2)

# TEST 2 : Établissement bleu
argent_avant = ryma.argent
champ_ble.appliquer_effet(partie, ryma)
assert ryma.argent == argent_avant + 1

# TEST 3 : Établissement vert
argent_avant = ryma.argent
boulangerie.appliquer_effet(partie, ryma)
assert ryma.argent == argent_avant + 1

# TEST 4 : Établissement vert spécial
ryma.ville.ajouter_carte(ferme)
argent_avant = ryma.argent
fromagerie.appliquer_effet(partie, ryma)
assert ryma.argent == argent_avant + 3

# TEST 5 : Établissement rouge
argent_ryma = ryma.argent
argent_elia = elia.argent

partie._indice_courant = 1

cafe.appliquer_effet(partie, ryma)

montant_paye = min(1, argent_elia)

assert ryma.argent == argent_ryma + montant_paye
assert elia.argent == argent_elia - montant_paye

# TEST 6 : Établissement rose
station_service.appliquer_effet(partie, ryma)
assert partie._passer_tour is True


# TEST 7 : Établissements violets
assert (stade.nom, stade.type, stade.cout) == ("Stade", "violet", 6)
assert (centre_daff.nom, centre_daff.type, centre_daff.cout) == ("Centre d'affaires", "violet", 8)
assert (chaine.nom, chaine.type, chaine.cout) == ("Chaîne de Télévision", "violet", 7)

assert stade.est_active(6, True) is True
assert stade.est_active(5, True) is False
assert stade.est_active(6, False) is False


# TEST 8 : Effet du Stade
argent_ryma = ryma.argent
argent_elia = elia.argent
argent_traye = traye.argent

stade.appliquer_effet(partie, ryma)

assert ryma.argent >= argent_ryma
assert elia.argent <= argent_elia
assert traye.argent <= argent_traye


# TEST 9 : Effet de la Chaîne de télévision
argent_ryma = ryma.argent
chaine.appliquer_effet(partie, ryma)

assert argent_ryma <= ryma.argent <= argent_ryma + 5


# TEST 10 : Effet du Centre d'affaires
cartes_ryma_avant = ryma.ville.etablissements.copy()
cartes_traye_avant = traye.ville.etablissements.copy()

centre_daff.appliquer_effet(partie, ryma)

assert ryma.ville.etablissements != cartes_ryma_avant
assert traye.ville.etablissements != cartes_traye_avant

assert len(ryma.ville.etablissements) == len(cartes_ryma_avant)
assert len(traye.ville.etablissements) == len(cartes_traye_avant)

# TEST 12 : Établissement rouge avec un joueur sans argent
elia._argent = 0
argent_ryma = ryma.argent

cafe.appliquer_effet(partie, ryma)

assert elia.argent == 0
assert ryma.argent == argent_ryma

# TEST 13 : Stade avec des adversaires sans argent
elia._argent = 0
traye._argent = 0
argent_ryma = ryma.argent

stade.appliquer_effet(partie, ryma)

assert elia.argent == 0
assert traye.argent == 0
assert ryma.argent == argent_ryma

# TEST 14 : Chaîne de télévision avec un adversaire sans argent
elia._argent = 0
argent_ryma = ryma.argent

chaine.appliquer_effet(partie, ryma)

assert ryma.argent == argent_ryma
assert elia.argent == 0

# TEST 15 : Refus d'un échange au Centre d'affaires
cartes_ryma_avant = ryma.ville.etablissements.copy()
cartes_elia_avant = elia.ville.etablissements.copy()

centre_daff.appliquer_effet(partie, ryma)

assert ryma.ville.etablissements == cartes_ryma_avant
assert elia.ville.etablissements == cartes_elia_avant