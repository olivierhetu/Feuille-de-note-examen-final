from composant import Composant

class Composite(Composant):
    def __init__(self,nom:str):
        super().__init__(nom)
        self._enfants : list[Composant]= []
        
    def ajouter(self,enfant:Composant):
        self._enfants.append(enfant)
    
    def prix_total(self):
        return sum(e.prix_total() for e in self._enfants)
    
    def nb_pieces(self):
        return sum(e.nb_pieces() for e in self._enfants)
    
    def afficher(self,prefixe:str=""):
        print(f"{prefixe}[{self.nom}]")
        for e in self._enfants:
            e.afficher(prefixe + "   ")
            
class SousSysteme(Composite):
    pass

class Voiture(Composite):
    pass