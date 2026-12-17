class CompteBancaire:

    def __init__(self, titulaire, solde_initial=0):
        self._titulaire = titulaire
        self.__solde = solde_initial
        self._operations = []

    # Déposer de l'argent
    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(f"Dépôt : +{montant} €")
            print("Dépôt effectué avec succès.")
        else:
            print("Montant invalide.")

    # Retirer de l'argent
    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(f"Retrait : -{montant} €")
            print("Retrait effectué avec succès.")
        else:
            print("Fonds insuffisants ou montant invalide.")

    # Consulter le solde
    @property
    def solde(self):
        return self.__solde

    # Consulter l'historique
    @property
    def operations(self):
        return self._operations.copy()

    # Afficher les informations
    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"

class CompteEpargne(CompteBancaire):

    def __init__(self, titulaire, solde_initial=0, taux_interet=0.03):
        super().__init__(titulaire, solde_initial)
        self.taux_interet = taux_interet

    # Calculer les intérêts annuels
    def calculer_interet(self):
        interet = self.solde * self.taux_interet
        return interet
