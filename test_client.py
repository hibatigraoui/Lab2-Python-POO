from client import Client, CompteBancaire

# Créer un client
cli = Client("Yassir")

# Déposer 300 €
cli.compte.deposer(300)

# Retirer 50 €
cli.compte.retirer(50)

# Afficher le client
cli.afficher()

c1 = CompteBancaire(500)
c2 = CompteBancaire(1000)

cli = Client("Yassir")

cli.compte.deposer(300)
cli.compte.retirer(50)

cli.afficher()

# Création du client
cli = Client("Yassir")

# Réalisation des opérations
cli.compte.deposer(300)
cli.compte.retirer(50)
cli.compte.deposer(100)

# Affichage du solde
cli.afficher()

# Affichage de l'historique
cli.compte.afficher_historique()
