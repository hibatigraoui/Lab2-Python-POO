
from datetime import datetime


class CompteBancaire:
    def __init__(self, solde_initial=0.0):
        self.__solde = solde_initial
        self.historique = []

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant

            date = datetime.now()
            operation = f"{date} : Dépôt de {montant} €"
            self.historique.append(operation)

            print("Dépôt effectué avec succès.")
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant

            date = datetime.now()
            operation = f"{date} : Retrait de {montant} €"
            self.historique.append(operation)

            print("Retrait effectué avec succès.")
        else:
            print("Fonds insuffisants ou montant invalide.")

    def get_solde(self):
        return self.__solde

    def afficher_historique(self):
        print("\n--- Historique des transactions ---")

        if len(self.historique) == 0:
            print("Aucune opération enregistrée.")
        else:
            for operation in self.historique:
                print(operation)


class Client:
    def __init__(self, nom):
        self.nom = nom
        self.compte = CompteBancaire()

    def afficher(self):
        print(f"Client : {self.nom}")
        print(f"Solde : {self.compte.get_solde()} €")
