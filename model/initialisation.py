from model.etablissement import (Bleu, Vert, Rouge,Rose, Stade, Centre_daff, Chaine, Vert_Special)

#cartes bleues
champ_ble = Bleu((1,), "Champ de blé",1, 1)
ferme = Bleu((2,), "Ferme",1, 1)
foret = Bleu((5,), "Forêt",1, 3)
verger = Bleu((10,), "Verger",3, 3)
mine = Bleu((9,), "Mine",5, 6)
#cartes vertes
boulangerie = Vert((2, 3), "Boulangerie",1, 1)
superette = Vert((4,), "Superette",3, 2)
fromagerie = Vert_Special((7,), "Fromagerie", 3, 5, ["Ferme"])
fabrique = Vert_Special((8,), "Fabrique de meubles", 3, 3, ["Mine", "Forêt"])
marche = Vert_Special((11,12), "Marché de fruits et légumes", 2, 2, ["Verger", "Champ de blé"])
#cartes rouges
cafe = Rouge((3,), "Café",1, 2)
resto = Rouge((9,10), "Restaurant",2, 3)
#cartes violettes
stade = Stade()
centre_daff = Centre_daff()
chaine = Chaine()
#cartes roses
station_service = Rose((10,),"Station de service","passer son tour",6)
# Toutes les cartes disponibles dans la réserve
cartes = [
    champ_ble, ferme, foret, verger, mine,
    boulangerie, superette, fromagerie, fabrique, marche,
    cafe, resto,
    stade, centre_daff, chaine,
    station_service
]