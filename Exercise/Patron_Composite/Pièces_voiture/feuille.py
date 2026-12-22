from composant import Composant

class Feuille(Composant):
    pass

class PieceSimple(Feuille):
    def __init__(self,nom:str,prix:float):
        super().__init__(nom)
        self.prix = prix
        
    def prix_total(self):
        return self.prix
    
    def nb_pieces(self):
        return 1
    
    def afficher(self,prefixe:str=""):
        print(f"{prefixe}{self.nom} ({self.prix} $)")