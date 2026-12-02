class Banque:
    def __init__(self, argent:int=54):
        self._argent=argent

    @property
    def argent(self):
        return self._argent

    def joueur_cree(self, montant:int=3):
        """chaque joueur créé fait baisser la banque de trois (faire en fct de la taille de la liste de joueur de Partie et multiplier la longueur par 3 (montant)?)"""

    def ajouter(self, montant:int):
        self.argent+=montant

    def retirer(self, montant:int):
        montant = min(montant, self._argent)
        self._argent -= montant
        return montant