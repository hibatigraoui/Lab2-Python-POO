from compte_bancaire import CompteBancaire, CompteEpargne

# Création d'un compte bancaire
compte = CompteBancaire("Ali", 1000)

# Déposer 200 €
compte.deposer(200)

# Retirer 150 €
compte.retirer(150)

# Afficher le compte
print(compte)

# Consulter le solde
print("Solde accessible (lecture) :", compte.solde)

# Essayer de modifier directement le solde
try:
    compte.solde = 500
except AttributeError as e:
    print("Erreur :", e)

compte = CompteBancaire("Ali", 1000)

compte.deposer(200)
compte.retirer(150)

print(compte.operations)

#test du compte épargne
compte = CompteEpargne("Ali", 1000, 0.05)

print("Solde :", compte.solde)
print("Intérêt annuel :", compte.calculer_interet())