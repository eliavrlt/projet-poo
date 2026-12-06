
from model.monument import Gare, Parc_attraction, Tour_radio, Centre_commercial
from model.initialisation import boulangerie, ferme
from model.partie import Partie
from model.joueur import Joueur
from model.ville import Ville

# Test 1 : Initialisation et construction de la Gare
gare = Gare()
print("Nom :", gare.nom)
print("Coût :", gare.cout)
print("État initial :", gare.construit)
# Résultat attendu : False

gare.construire()
print("État après construction :", gare.construit)
# Résultat attendu : True

print(gare.appliquer_effet())  # Entrer 1 ou 2
# Test 1 réussi

# Test 2 : Initialisation et fonctionnement du Parc d'attractions
parc = Parc_attraction()
print("Nom :", parc.nom)
print("Coût :", parc.cout)
print("État initial :", parc.construit)
print("Sans construction :", parc.rejouer([4, 4]))
# Résultat attendu : False

parc.construire()
print("Avec deux dés identiques :", parc.rejouer([4, 4]))
# Résultat attendu : True

print("Avec deux dés différents :", parc.rejouer([4, 5]))
# Résultat attendu : False

print("Avec un seul dé :", parc.rejouer([4]))
# Résultat attendu : False
# Test 2 réussi

# Test 3 : Initialisation et fonctionnement de la Tour radio
ville1 = Ville()
traye = Joueur("Traye", 3, ville1)

ville2 = Ville()
elia = Joueur("Elia", 3, ville2)

ville3 = Ville()
ryma = Joueur("Ryma", 3, ville3)

partie = Partie([elia, traye, ryma], 50)
tour = Tour_radio()

print("Nom :", tour.nom)
print("Coût :", tour.cout)
print("État initial :", tour.construit)
# Résultat attendu : Tour radio, 22, False

print("Sans construction :", tour.appliquer_effet(partie, [3, 6], True))
# Résultat attendu : [3, 6]

tour.construire()
print("Sans relance :", tour.appliquer_effet(partie, [3, 6], False))
# Résultat attendu : [3, 6]

print("Avec relance :", tour.appliquer_effet(partie, [3, 6], True))
# Résultat attendu : une nouvelle liste de deux résultats
# Test 3 réussi

centre=Centre_commercial()

print("Nom :", centre.nom)
print("Coût :", centre.cout)
print("État initial :", centre.construit)
# Résultat attendu : Tour radio, 22, False

print("Sans construction :", centre.appliquer_effet(boulangerie))
# Résultat attendu : 0

centre.construire()
print("possède une des cartes :", centre.appliquer_effet(boulangerie))
# Résultat attendu : 1

print("ne possède pas une des cartes :", centre.appliquer_effet(ferme))
# Résultat attendu : 0