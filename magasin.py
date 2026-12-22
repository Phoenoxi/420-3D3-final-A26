# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================
from src.composantVentes import ComposantVentes
from src.feuille import Feuille
from src.composite import Composite
# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================

class RegistreVentes:     
    _instance = None  # mémorise l'instance unique
    def __new__(cls):
        if cls._instance is None:
            
            cls._instance = super().__new__(cls)
            
            cls._instance._initialiser()
        return cls._instance

    def _initialiser(self):
        self._ventes = []   # chaque vente : {"employe": str, "montant": float, "categorie": str}


    def enregistrer(self,employe_nom: str, montant: float, categorie: str) -> None:
        self._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})


    def total_par_categorie(self) -> dict:
        totaux = {}
        for v in self._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux


    def historique(self) -> list:
        return list(self._ventes)

    def ventes_par_employe(self,employe_nom: str) -> float:
        total = 0.0
        for v in self._ventes:
            if v["employe"] == employe_nom:
                total += v["montant"]
        return total

    def transaction_par_employe(self,employe_nom: str) -> int:
        count = 0
        for v in self._ventes:
            if v["employe"] == employe_nom:
                count += 1
        return count         

registre = RegistreVentes() 
# ============================================================
# Employe
# ============================================================

class Employe(Feuille):
    def __init__(self, nom: str):
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        return RegistreVentes().ventes_par_employe(self.nom)

    def nombre_transactions(self) -> int:
        return RegistreVentes().transaction_par_employe(self.nom)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Succursale
# ============================================================

class Succursale(Composite):
    pass


# ============================================================
# Region
# ============================================================

class Region(Composite):
    pass


# ============================================================
# Compagnie
# ============================================================

class Compagnie(Composite):
    pass


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Ventes
    RegistreVentes().enregistrer("Alice", 59.99, "Jeux vidéo")
    RegistreVentes().enregistrer("Alice", 24.50, "Cartes à collectionner")
    RegistreVentes().enregistrer("Bob",   89.99, "Jeux vidéo")
    RegistreVentes().enregistrer("Carol", 44.00, "Jeux de société")
    RegistreVentes().enregistrer("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter(alice)
    montreal.ajouter(bob)

    laval = Succursale("Laval")
    laval.ajouter(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter(montreal)
    quebec.ajouter(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {RegistreVentes().total_par_categorie()}")
