from typing import TYPE_CHECKING
from model.monument import Monument, Gare, Centre_commercial, Parc_attraction, Tour_radio
from model.initialisation import champ_ble, boulangerie
if TYPE_CHECKING:
    from model.etablissement import Etablissement

class Ville:
    def __init__(self):
        self._etablissement = [champ_ble, boulangerie]
        self._monument = [
            Gare(),
            Centre_commercial(),
            Parc_attraction(),
            Tour_radio()
        ]

    @property
    def monuments(self):
        return self._monument

    @property
    def etablissements(self):
        return self._etablissement

    def ajouter_carte(self, etablissement:"Etablissement"): #ici on ajoute seulement les établissements 
                                                            #puisque les monuments sont activés plutot qu'achetésù
        self._etablissement.append(etablissement)
    

    def retirer_carte(self, etablissement:"Etablissement"):
        self._etablissement.remove(etablissement)

    def a_monument(self, nom:str)->bool:
        for monument in self._monument:
            if monument.nom== nom and monument.construit:
                return True
        return False