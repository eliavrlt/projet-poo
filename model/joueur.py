from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from model.ville import Ville
    
class Joueur:
    def __init__(self, nom:str, argent:int, ville:"Ville"):
        self._nom=nom
        self._argent=argent #initialisé à 3 mais pas pratique pour les tests
        self._ville=ville

    @property
    def nom(self)->str:
        return self._nom
    
    @property
    def argent(self)->int:
        return self._argent
    
    @property
    def ville(self) -> "Ville":
        return self._ville

    def recevoir_argent(self, montant:int):
        self._argent+=montant

    def payer(self, montant:int):
        if montant<=self._argent:
            self._argent-=montant
            return montant
        else: 
            paiement=self._argent # on garde la valeur du paiement avant de mettre à 0 pour savoir quel montant a été payé
            self._argent=0
            return paiement

    