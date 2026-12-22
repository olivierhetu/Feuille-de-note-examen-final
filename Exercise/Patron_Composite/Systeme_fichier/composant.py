from abc import ABC, abstractmethod

class Composant(ABC):
    def __init__(self, nom:str):
        self.nom =nom
    
    @abstractmethod
    def calculer_taille(self) -> int:
        pass
    
    @abstractmethod
    def nb_fichiers(self) -> int:
        pass
    
    @abstractmethod
    def afficher(self, prefixe: str = "")-> None:
        pass