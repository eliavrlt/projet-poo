from model.reserve import Reserve
from model.initialisation import cartes

reserve = Reserve()
# Test 1 : Initialisation de la réserve
for carte in cartes:
    print(carte.nom, ":", reserve._cartes[carte.nom]["quantite"])
# Test 1  réussi

# Test 2 : Vérification de la disponibilité des cartes
print(reserve.est_disponible("Champ de blé"))
print(reserve.est_disponible("Stade"))
print(reserve.est_disponible("Carte inconnue"))
reserve.afficher_cartes_disponibles()
# Test 2  réussi

# Test 3 : Retrait d'une carte de la réserve
carte = reserve.prendre_carte("Stade")
reserve.afficher_cartes_disponibles()
# Test 3  réussi

# Test 4 : Épuisement du stock d'une carte
for i in range(7):
    carte = reserve.prendre_carte("Station de service")
    print(f"Retrait {i + 1} :", carte)

print("\n --- apres achat de 6 stations de service ---")
reserve.afficher_cartes_disponibles()
# Test 4  réussi

# Test 5 : Retrait d'une carte inexistante
carte = reserve.prendre_carte("Carte inconnue")
print(carte)
# Test 5  réussi