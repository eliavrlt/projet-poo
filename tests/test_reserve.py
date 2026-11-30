from model.reserve import Reserve

reserve = Reserve()

print(reserve.est_disponible("Champ de blé"))
print(reserve.est_disponible("Stade"))
print(reserve.est_disponible("Carte inconnue"))

reserve.afficher_cartes_disponibles()
carte = reserve.prendre_carte("Ferme")
print(carte)
reserve.afficher_cartes_disponibles()