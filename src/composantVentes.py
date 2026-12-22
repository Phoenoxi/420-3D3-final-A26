from abc import ABC, abstractmethod


class ComposantVentes(ABC):
    
    def __init__(self, nom: str):
        self._nom = nom


    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass