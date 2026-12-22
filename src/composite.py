from src.composantVentes import ComposantVentes
from abc import ABC, abstractmethod



class Composite(ComposantVentes, ABC):


    def __init__(self, nom: str):
        super().__init__(nom)
        self._nom = nom
        self._enfants: list[Composant] = []
    
    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, enfant: Composant) -> None:
        self._enfants.append(enfant)


    def ventes_totales(self) -> float:
        total = 0.0
        total +=sum(e.ventes_totales() for e in self._enfants)
        return total

    def nombre_transactions(self) -> int:
        count = 0
        count += sum(e.nombre_transactions() for e in self._enfants)
        return

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent

        print(f"{prefix} {self.__class__.__name__.lower()} : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._enfants:
            e.afficher(indent + 1)