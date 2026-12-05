from model.banque import Banque

banque = Banque()

# Test 1 : initialisation
assert banque.argent == 54

# Test 2 : retirer de l'argent
banque.retirer(50)
assert banque.argent == 4

# Test 3 : ajouter de l'argent
banque.ajouter(50)
assert banque.argent == 54

# Test 4 : retirer trop d'argent
assert banque.retirer(100) == 54
assert banque.argent == 0

# Test 4 : retirer de l'argent avec banque vide
assert banque.retirer(100) == 0
assert banque.argent == 0




