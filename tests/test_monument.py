from model.monument import Gare, Parc_attraction, Tour_radio
from model.partie import Partie
from model.joueur import Joueur
from model.ville import Ville

# Création d'un monument
gare = Gare()

# Vérification des informations
print("Nom :", gare.nom)
print("Coût :", gare.cout)
print("État initial :", gare.construit)

# Construction du monument
gare.construire()

# Vérification après construction
print("État après construction :", gare.construit)

print(gare.appliquer_effet())


parc=Parc_attraction()

# Vérification des informations
print("Nom :", parc.nom)
print("Coût :", parc.cout)

print(parc.rejouer([4,4]))
parc.construire()
print(parc.rejouer([4,4]))

ville1=Ville()
traye=Joueur("Traye", 3, ville1)
ville2=Ville()
elia=Joueur("Elia", 3, ville2)
ville3=Ville()
ryma=Joueur("Ryma", 3, ville3)

tour=Tour_radio()
partie=Partie([elia, traye, ryma], 50)

# Vérification des informations
print("Nom :", tour.nom)
print("Coût :", tour.cout)
tour.construire()
print(tour.appliquer_effet(partie, [3,6]))


