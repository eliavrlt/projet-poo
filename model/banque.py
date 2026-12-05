class Banque:
    def __init__(self, argent:int=54):
        self._argent=argent

    @property
    def argent(self):
        return self._argent

    def ajouter(self, montant: int):
        if montant < 0:
            raise ValueError("Le montant doit être positif ou nul")
        self._argent += montant


    def retirer(self, montant: int) -> int:
            if montant < 0:
                raise ValueError("Le montant doit être positif ou nul")

            montant = min(montant, self._argent)
            self._argent -= montant
            return montant