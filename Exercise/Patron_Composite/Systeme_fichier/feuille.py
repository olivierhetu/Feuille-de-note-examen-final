from composant import Composant

class Feuille(Composant):
    pass
class Fichier(Feuille):
    def __init__(self,nom:str,taille:int):
        super().__init__(nom)
        self.taille=taille
        
    def calculer_taille(self)-> int:
        return self.taille
    
    def nb_fichiers(self)-> int:
        return 1

    def afficher(self,prefixe: str ="")-> None:
        print(f"{prefixe}{self.nom} ({self.taille} Ko)")