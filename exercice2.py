class CompteBancaire:
    def __init__(self, solde=0.0):
        self.__solde = solde

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
        else:
            print("Montant invalide")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
        else:
            print("Fonds insuffisants")

    def get_solde(self):
        return self.__solde


class Client:
    def __init__(self, nom, solde=0.0):
        self.nom = nom
        self.compte = CompteBancaire(solde)

    def afficher(self):
        print(f"Client : {self.nom}, Solde : {self.compte.get_solde()}€")


client = Client("Sara", 100.0)
client.compte.deposer(400)
client.compte.retirer(150)
client.compte.retirer(1000)
client.afficher()