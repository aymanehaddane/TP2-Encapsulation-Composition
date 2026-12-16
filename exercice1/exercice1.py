class CompteBancaire:
    def __init__(self, titulaire, solde=0):
        self._titulaire = titulaire
        self.__solde = solde

    @property
    def solde(self):
        return self.__solde

    def deposer(self, montant):
        if montant <= 0:
            print("Erreur : montant invalide")
            return
        self.__solde += montant
        print(f"Dépôt de {montant} € effectué")

    def retirer(self, montant):
        if montant <= 0 or montant > self.__solde:
            print("Erreur : retrait impossible")
            return
        self.__solde -= montant
        print(f"Retrait de {montant} € effectué")

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.__solde} €"


compte = CompteBancaire("Sara", 500)
compte.deposer(300)
compte.retirer(100)
compte.retirer(2000)
print(compte)
print("Solde :", compte.solde)

try:
    compte.solde = 1000
except AttributeError:
    print("Impossiblee de modifier le solde directement")