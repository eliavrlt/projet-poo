from model.ville import Ville
from model.initialisation import ferme, boulangerie,champ_ble,stade

ville = Ville()
# Test 1 : Initialisation de la ville
for carte in ville.etablissements:
    print(carte.nom)
# Test 1 reussi

# Test 2 : Initialisation des monuments
for monument in ville.monuments:
    print(monument.nom, ":", monument.construit)
# Test 1 reussi

# Test 3 : Ajout d'un établissement
ville.ajouter_carte(ferme)
for carte in ville.etablissements:
    print(carte.nom)

# Test 4 : 