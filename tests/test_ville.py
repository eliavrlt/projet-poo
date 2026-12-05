from model.ville import Ville
from model.initialisation import ferme, boulangerie,champ_ble,stade

ville = Ville()
# Test 1 : Initialisation de la ville
for carte in ville.etablissements:
    print(carte.nom)
# Test 1 réussi

# Test 2 : Initialisation des monuments
for monument in ville.monuments:
    print(monument.nom, ":", monument.construit)
# Test 2 réussi

# Test 3 : Ajout d'un établissement
ville.ajouter_carte(ferme)
for carte in ville.etablissements:
    print(carte.nom)
# Test 3 réussi

# Test 4 : Retrait d'un établissement
ville.retirer_carte(ferme)
for carte in ville.etablissements:
    print(carte.nom)
# Test 4 réussi

# Test 5 : Vérifier si un monument est construit
# Cas 1 : Le monument n'est pas construit
print("Gare construite ?", ville.a_monument("Gare"))
# Cas 2 : Construire la Gare
gare = ville.monuments[0]
gare.construire()
print("Gare construite ?", ville.a_monument("Gare"))
