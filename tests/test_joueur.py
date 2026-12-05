from model.joueur import Joueur
from model.ville import Ville

ville = Ville()
elia = Joueur("Elia", 3, ville)

# Test 1 : initialisation
assert elia.nom == "Elia"
assert elia.argent == 3
assert elia.ville == ville

# Test 2 : réception d'argent
elia.recevoir_argent(50)
assert elia.argent == 53

# Test 3 : paiement inférieur à l'argent disponible
assert elia.payer(10) == 10
assert elia.argent == 43

# Test 4 : paiement supérieur à l'argent disponible
assert elia.payer(50) == 43
assert elia.argent == 0

# Test 5 : paiement sans argent
assert elia.payer(6) == 0
assert elia.argent == 0

# Test 6 : paiement égal à l'argent disponible
elia.recevoir_argent(5)
assert elia.payer(5) == 5
assert elia.argent == 0