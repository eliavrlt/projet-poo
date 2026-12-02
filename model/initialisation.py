from model.etablissement import (Bleu, Vert, Rouge, Stade, Centre_daff, Chaine, Fromagerie, Fabrique, Marche)

#cartes bleues
champ_ble = Bleu((1,), "Champ de blé",1, 1)
ferme = Bleu((2,), "Ferme",1, 1)
foret = Bleu((5,), "Forêt",1, 3)
verger = Bleu((10,), "Verger",3, 3)
mine = Bleu((9,), "Mine",5, 6)
#cartes vertes
boulangerie = Vert((2, 3), "Boulangerie",1, 1)
superette = Vert((4,), "Superette",3, 2)
fromagerie = Fromagerie()
fabrique = Fabrique()
marche = Marche()
#cartes rouges
cafe = Rouge((3,), "Café",1, 2)
resto = Rouge((9,10), "Restaurant",2, 3)
#cartes violettes
stade=Stade()
centre_daff=Centre_daff()
chaine=Chaine()