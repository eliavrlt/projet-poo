from model.etablissement import Etablissement
from model.initialisation import stade, centre_daff, chaine
from model.initialisation import champ_ble, ferme, foret, verger, mine, boulangerie,superette, marche, cafe, fabrique, fromagerie, resto
from model.partie import Partie
from model.joueur import Joueur
from model.ville import Ville

ville1=Ville()
traye=Joueur("Traye", 3, ville1)
ville2=Ville()
elia=Joueur("Elia", 3, ville2)
ville3=Ville()
ryma=Joueur("Ryma", 3, ville3)
partie=Partie([ryma, elia, traye], 42)

print(boulangerie.appliquer_effet(ryma))
print(boulangerie.appliquer_effet(ryma))
print(boulangerie.appliquer_effet(ryma))
print(boulangerie.appliquer_effet(ryma))
print(boulangerie.appliquer_effet(ryma))
print(boulangerie.appliquer_effet(ryma))
print(boulangerie.appliquer_effet(ryma))
print(boulangerie.appliquer_effet(ryma))
print(ryma._argent)
partie.achat_cartes()

partie.echanger_carte(ryma, elia, champ_ble, boulangerie)

print("Cartes de Ryma :")
for carte in ryma.ville.etablissements:
    print(carte.nom)

print("Cartes d'Elia :")
for carte in elia.ville.etablissements:
    print(carte.nom)


# On donne un Centre d'affaires à Elia
elia.ville.ajouter_carte(centre_daff)

# On donne un Café à Ryma
ryma.ville.ajouter_carte(cafe)

# Activation directe du Centre d'affaires
centre_daff.appliquer_effet(partie, elia)

# Vérification après l'échange
for joueur in partie._joueurs:
    print("\nCartes de", joueur.nom)

    for carte in joueur.ville.etablissements:
        print(carte.nom)




