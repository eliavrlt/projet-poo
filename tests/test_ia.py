from model.joueur import Joueur
from model.ia import IA, IA_plus_cher, IA_Analytique
from model.ville import Ville
from model.partie import Partie
from model.etablissement import Centre_daff, Violet
from model.initialisation import champ_ble, ferme, mine, boulangerie

joueur1 = IA("IA 1", 3, Ville())
joueur2 = IA("IA 2", 3, Ville())
joueur3= IA_plus_cher("IA stratège", 2, Ville())

partie1 = Partie([joueur1, joueur2]) # IA vs IA


# Test 1: lancer_de()

# Cas 1 : sans Gare
print("\nTest lancer_de sans Gare :")
print("Nombre de dés choisi :", joueur1.lancer_de(partie1))

# Cas 2 : avec Gare
joueur1.ville.monuments[0].construire()

print("\nTest lancer_de avec Gare :")
print("Nombre de dés choisi :", joueur1.lancer_de(partie1))
# Test 1 réussi


# Test 2 : choisir_joueur()

# On vérifie si l'IA ne se choisit pas elle-même 
print("\nTest choisir_joueur :")

adversaire = joueur1.choisir_joueur(partie1)

print("IA 1 a choisi :", adversaire.nom)
# Test 2 réussi


# Test 3 : choisir_carte()

# L'IA choisit un établissement qui n'est pas violet,
# Elle renvoie None si elle ne possède aucun établissement échangeable
print("\nTest choisir_carte :")

carte = joueur1.choisir_carte(partie1, joueur1)

if carte is not None:
    print("Carte choisie par IA 1 :", carte.nom)
else:
    print("Aucune carte échangeable.")
# Test 3 réussi


# Test 4 : achat_cartes()

print("\nTest achat_cartes :")

achat = joueur1.achat_cartes(partie1)

print("Achat choisi par IA 1 :", achat)
# Test 4 réussi


# Test 5 : souhaite_relancer()

# Renvoie True ou False
print("\nTest souhaite_relancer :")

choix = joueur1.souhaite_relancer(partie1)

print("IA 1 souhaite relancer :", choix)
# Test 5 réussi


# Test 6 : choisir_carte() sans carte échangeable

print("\nTest choisir_carte sans carte échangeable :")

# On vide les établissements de IA 1
joueur1.ville.etablissements.clear()

# On ajoute uniquement des établissements violets
for nom, infos in partie1._reserve._cartes.items():
    carte = infos["objet"]
    if isinstance(carte, Violet):
        joueur1.ville.etablissements.append(carte)

carte = joueur1.choisir_carte(partie1, joueur1)

print("Carte choisie :", carte)
# Test 6 réussi


# Test 7 : achat_cartes() sans assez d'argent

print("\nTest achat_cartes sans assez d'argent :")

ia= IA("IA", 0, Ville())

achat = ia.achat_cartes(partie1)

print("Achat choisi :", achat)
# Test 7 réussi


# Test 8 : effet du Centre d'affaires

# On ajoute des établissements aux deux IA
carte1 = partie1._reserve._cartes["Champ de blé"]["objet"]
carte2 = partie1._reserve._cartes["Ferme"]["objet"]

joueur1.ville.etablissements.append(carte1)
joueur2.ville.etablissements.append(carte2)

# On crée le Centre d'affaires
centre = Centre_daff()

# On déclenche son effet
centre.appliquer_effet(partie1, joueur1)

# On affiche les établissements après l'échange
print("Établissements de IA 1 :", [c.nom for c in joueur1.ville.etablissements])
print("Établissements de IA 2 :", [c.nom for c in joueur2.ville.etablissements])
# Test 8  réussi

"""test pour la deuxieme IA"""
# Test 1 : aucune carte achetable
ia = IA_plus_cher("IA stratégique", 0, Ville())
partie = Partie([ia, adversaire], 50)

assert ia.achat_cartes(partie) is None


# Test 2 : argent inférieur à 4 pièces
ia = IA_plus_cher("IA stratégique", 3, Ville())
partie = Partie([ia, adversaire], 50)

cartes = partie.cartes_achetables()
noms = [carte.nom for carte in cartes]

choix = ia.achat_cartes(partie)

assert choix is None or choix in noms


# Test 3 : argent supérieur ou égal à 4 pièces
ia = IA_plus_cher("IA stratégique", 8, Ville())
partie = Partie([ia, adversaire], 50)

cartes = partie.cartes_achetables()
noms = [carte.nom for carte in cartes]

choix = ia.achat_cartes(partie)

assert choix is None or choix in noms


# Tests de IA_Analytique

print("\n--- Tests de IA_Analytique ---")

# Test 1 : choisir l'adversaire qui possède la carte échangeable la plus chère
ia = IA_Analytique("IA analytique", 10, Ville())
adversaire1 = Joueur("Joueur 1", 10, Ville())
adversaire2 = Joueur("Joueur 2", 10, Ville())

partie = Partie([ia, adversaire1, adversaire2], 50)

adversaire1.ville.ajouter_carte(champ_ble)
adversaire2.ville.ajouter_carte(mine)

choix = ia.choisir_joueur(partie)

print("\nTest 1 : choisir_joueur()")
print("Adversaire choisi :", choix.nom)
assert choix is adversaire2
#Test 1 réussi

# Test 2 : choisir sa carte échangeable la moins chère
ia.ville.ajouter_carte(mine)
ia.ville.ajouter_carte(champ_ble)

carte = ia.choisir_carte(partie, ia)

print("\nTest 2 : choisir_carte() dans sa propre ville")
print("Carte choisie :", carte.nom)
assert carte is champ_ble
#Test 2 réussi

# Test 3 : choisir la carte échangeable la plus chère chez l'adversaire
carte = ia.choisir_carte(partie, adversaire2)

print("\nTest 3 : choisir_carte() chez l'adversaire")
print("Carte choisie :", carte.nom)
assert carte is mine
#Test 3 réussi

# Test 4 : ignorer les établissements violets
adversaire3 = Joueur("Joueur 3", 10, Ville())
partie = Partie([ia, adversaire3], 50)

adversaire3.ville.etablissements.clear()
adversaire3.ville.ajouter_carte(Centre_daff())

choix = ia.choisir_joueur(partie)

print("\nTest 4 : ignorer les établissements violets")
print("Adversaire choisi :", choix)
assert choix is None
#Test 4 réussi

# Test 5 : aucune carte échangeable chez le joueur
carte = ia.choisir_carte(partie, adversaire3)

print("\nTest 5 : aucune carte échangeable")
print("Carte choisie :", carte)
assert carte is None
#Test 5 réussi