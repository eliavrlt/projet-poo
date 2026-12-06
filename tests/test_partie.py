from model.partie import Partie
from model.joueur import Joueur
from model.ia import IA
from model.ville import Ville
from model.monument import Tour_radio, Parc_attraction
from model.initialisation import ferme, mine, cafe, fromagerie, stade, chaine, station_service


# Test 1 : création d'une partie
elia = Joueur("Elia", 3, Ville())
ryma = Joueur("Ryma", 3, Ville())
partie = Partie([elia, ryma], 50)

print("\nTest 1 : création d'une partie")
print("Joueur actuel :", partie.joueur_actuel.nom, "(attendu : Elia)")
print("Gagnant :", partie.gagnant, "(attendu : None)")
print("Argent de la banque :", partie.banque.argent, "(attendu : 48)")   # 54 - 3 - 3
# Test 1 réussi


# Test 2 : une partie avec un seul joueur doit être refusée
print("\nTest 2 : un seul joueur")
try:
    Partie([elia])
    print("Aucune erreur : problème !")
except ValueError:
    print("Erreur ValueError bien levée (attendu)")
# Test 2 réussi


# Test 3 : lancer_des()
partie = Partie([elia, ryma], 50)

print("\nTest 3 : lancer_des")
print("1 dé :", partie.lancer_des(1), "(attendu : 1 valeur entre 1 et 6)")
print("2 dés :", partie.lancer_des(2), "(attendu : 2 valeurs entre 1 et 6)")
# Test 3 réussi


# Test 4 : avec la même graine, on obtient les mêmes dés
partie_a = Partie([elia, ryma], 7)
partie_b = Partie([elia, ryma], 7)

print("\nTest 4 : même graine")
print("Partie A :", partie_a.lancer_des(2))
print("Partie B :", partie_b.lancer_des(2), "(attendu : les mêmes valeurs que A)")
# Test 4 réussi


# Test 5 : joueur_suivant() avec 3 joueurs
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
j2 = Joueur("J2", 3, Ville())
partie = Partie([j0, j1, j2], 1)

print("\nTest 5 : joueur_suivant")
partie.joueur_suivant()
print("Indice :", partie.indice_courant, "(attendu : 1)")
partie.joueur_suivant()
print("Indice :", partie.indice_courant, "(attendu : 2)")
partie.joueur_suivant()
print("Indice :", partie.indice_courant, "(attendu : 0, on revient au début)")
# Test 5 réussi


# Test 6 : passer_tour_suivant() saute un joueur
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
j2 = Joueur("J2", 3, Ville())
partie = Partie([j0, j1, j2], 1)

print("\nTest 6 : passer_tour_suivant")
partie.passer_tour_suivant()
partie.joueur_suivant()
print("Indice :", partie.indice_courant, "(attendu : 2, J1 est sauté)")
partie.joueur_suivant()
print("Indice :", partie.indice_courant, "(attendu : 0, le saut ne se répète pas)")
# Test 6 réussi


# Test 7 : paiement_rouges() avec un Café (numéro 3)
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)
j1.ville.ajouter_carte(cafe)          # J1 possède un Café, c'est J0 qui joue

print("\nTest 7 : paiement_rouges")
partie.paiement_rouges(3)
print("Argent de J0 :", j0.argent, "(attendu : 2)")
print("Argent de J1 :", j1.argent, "(attendu : 4)")
# Test 7 réussi


# Test 8 : paiement_rouges() avec un mauvais numéro
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)
j1.ville.ajouter_carte(cafe)

print("\nTest 8 : paiement_rouges avec un mauvais numéro")
partie.paiement_rouges(5)
print("Argent de J0 :", j0.argent, "(attendu : 3)")
print("Argent de J1 :", j1.argent, "(attendu : 3)")
# Test 8 réussi


# Test 9 : paiement_rouges() quand le joueur n'a pas d'argent
j0 = Joueur("J0", 0, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)
j1.ville.ajouter_carte(cafe)

print("\nTest 9 : paiement_rouges sans argent")
partie.paiement_rouges(3)
print("Argent de J0 :", j0.argent, "(attendu : 0, il ne peut pas payer)")
print("Argent de J1 :", j1.argent, "(attendu : 3)")
# Test 9 réussi


# Test 10 : revenu() avec une carte bleue (Ferme) et une verte (Boulangerie)
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)
j1.ville.ajouter_carte(ferme)         # bleue : rapporte à J1 même pendant le tour de J0

print("\nTest 10 : revenu avec le numéro 2")
partie.revenu(2)
print("Argent de J0 :", j0.argent, "(attendu : 4, sa Boulangerie)")
print("Argent de J1 :", j1.argent, "(attendu : 4, sa Ferme)")
print("Argent de la banque :", partie.banque.argent, "(attendu : 46)")
# Test 10 réussi


# Test 11 : revenu() avec la Fromagerie (3 pièces par Ferme)
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)
j0.ville.ajouter_carte(fromagerie)
j0.ville.ajouter_carte(ferme)
j0.ville.ajouter_carte(ferme)         # 2 Fermes

print("\nTest 11 : Fromagerie avec 2 Fermes")
partie.revenu(7)
print("Argent de J0 :", j0.argent, "(attendu : 9, soit 3 + 2 x 3)")
# Test 11 réussi


# Test 12 : paiement_violets() avec le Stade (2 pièces de chaque adversaire)
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
j2 = Joueur("J2", 3, Ville())
partie = Partie([j0, j1, j2], 1)
j0.ville.ajouter_carte(stade)

print("\nTest 12 : Stade")
partie.paiement_violets(6)
print("Argent de J0 :", j0.argent, "(attendu : 7)")
print("Argent de J1 :", j1.argent, "(attendu : 1)")
print("Argent de J2 :", j2.argent, "(attendu : 1)")
# Test 12 réussi


# Test 13 : activation_roses() avec la Station de service (numéro 10)
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
j2 = Joueur("J2", 3, Ville())
partie = Partie([j0, j1, j2], 1)
j0.ville.ajouter_carte(station_service)

print("\nTest 13 : Station de service")
partie.activation_roses(10)
partie.joueur_suivant()
print("Indice :", partie.indice_courant, "(attendu : 2, J1 passe son tour)")
# Test 13 réussi


# Test 14 : cartes_achetables() selon l'argent
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)

print("\nTest 14 : cartes_achetables avec 3 pièces")
noms = []
for carte in partie.cartes_achetables():
    noms.append(carte.nom)
print("Ferme achetable :", "Ferme" in noms, "(attendu : True)")
print("Mine achetable :", "Mine" in noms, "(attendu : False, elle coûte 6)")
print("Gare achetable :", "Gare" in noms, "(attendu : False, elle coûte 4)")
# Test 14 réussi


# Test 15 : on ne peut pas acheter deux fois la même carte violette
j0 = Joueur("J0", 20, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)

print("\nTest 15 : une seule carte violette par joueur")
noms = []
for carte in partie.cartes_achetables():
    noms.append(carte.nom)
print("Stade achetable avant achat :", "Stade" in noms, "(attendu : True)")
j0.ville.ajouter_carte(stade)
noms = []
for carte in partie.cartes_achetables():
    noms.append(carte.nom)
print("Stade achetable après achat :", "Stade" in noms, "(attendu : False)")
# Test 15 réussi

# Test 16 : achat refusé si le joueur possède déjà l'établissement violet
j0 = Joueur("J0", 20, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)

j0.ville.ajouter_carte(stade)
argent_avant = j0.argent

print("\nTest 16 : achat d'un Stade déjà possédé")
resultat = partie.achat_cartes()
print("Achat effectué :", resultat, "(attendu : False)")
print("Argent de J0 :", j0.argent, "(attendu :", argent_avant, ")")
print("Nombre de Stades :", sum(1 for carte in j0.ville.etablissements if carte.nom == "Stade"), "(attendu : 1)")
# Test 16 réussi


# Test 17 : echanger_carte()
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)
j0.ville.ajouter_carte(ferme)
j1.ville.ajouter_carte(mine)

print("\nTest 16 : échange d'une Ferme contre une Mine")
partie.echanger_carte(j0, j1, ferme, mine)
print("J0 possède la Mine :", mine in j0.ville.etablissements, "(attendu : True)")
print("J0 possède la Ferme :", ferme in j0.ville.etablissements, "(attendu : False)")
print("J1 possède la Ferme :", ferme in j1.ville.etablissements, "(attendu : True)")
# Test 17 réussi


# Test 18 : victoire()
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)

print("\nTest 17 : victoire")
print("Au départ :", partie.victoire(), "(attendu : False)")
for monument in j0.ville.monuments:
    monument.construire()
print("Avec les 4 monuments :", partie.victoire(), "(attendu : True)")
# Test 18 réussi


# Test 19 : la Tour radio relance avec le générateur de la partie
partie = Partie([Joueur("J0", 3, Ville()), Joueur("J1", 3, Ville())], 5)
partie_identique = Partie([Joueur("J0", 3, Ville()), Joueur("J1", 3, Ville())], 5)
tour = Tour_radio()
tour.construire()

print("\nTest 18 : Tour radio")
print("Avec relance :", tour.appliquer_effet(partie, [3], True), "(attendu :", partie_identique.lancer_des(1), ")")
print("Sans relance :", tour.appliquer_effet(partie, [3], False), "(attendu : [3])")
# Test 19 réussi


# Test 20 : le Parc d'attractions fait rejouer sur un double
parc = Parc_attraction()

print("\nTest 19 : Parc d'attractions")
print("Pas construit, double :", parc.rejouer([3, 3]), "(attendu : False)")
parc.construire()
print("Construit, double :", parc.rejouer([3, 3]), "(attendu : True)")
print("Construit, pas de double :", parc.rejouer([3, 4]), "(attendu : False)")
# Test 20 réussi


# Test 21 : achat_cartes() par une IA
ia1 = IA("IA 1", 3, Ville())
ia2 = IA("IA 2", 3, Ville())
partie = Partie([ia1, ia2], 3)

print("\nTest 20 : achat par une IA")
achat = partie.achat_cartes()
print("Achat effectué :", achat, "(attendu : True ou False)")
# Test 21 réussi


# Test 22 : un tour complet d'une IA
ia1 = IA("IA 1", 3, Ville())
ia2 = IA("IA 2", 3, Ville())
partie = Partie([ia1, ia2], 4)

print("\nTest 21 : un tour complet")
resultats, total = partie.tour_joueur()
print("Dés :", resultats, "| total :", total, "(attendu : total = somme des dés)")
print("Joueur actuel :", partie.joueur_actuel.nom, "(attendu : IA 2)")
# Test 22 réussi

# Test 23 : achat d'une Ferme par un joueur humain (taper puis Ferme)
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)
print(partie.achat_cartes())             
print("Argent de J0 :", j0.argent, "(attendu : True, et J0 a 2 pièces)")
# Test 23 réussi

# Test 24 : choix d'un adversaire par un joueur humain (taper 1)
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 3, Ville())
partie = Partie([j0, j1], 1)
print(partie.choisir_joueur(j0).nom)     # attendu : J1
# Test 24 réussi

# Test 25 : Chaîne de télévision (taper 1 pour viser J1)
j0 = Joueur("J0", 3, Ville())
j1 = Joueur("J1", 10, Ville())
partie = Partie([j0, j1], 1)
j0.ville.ajouter_carte(chaine)
partie.paiement_violets(6)
print(j0.argent, j1.argent)              # attendu : 8 et 5
# Test 25 réussi

# Test final : une partie complète entre deux IA
ia1 = IA("IA 1", 3, Ville())
ia2 = IA("IA 2", 3, Ville())
partie = Partie([ia1, ia2], 50)
partie.jouer()
# Test final réussi
