from composant import Composant


class Composite(Composant):
    def __init__(self,nom:str):
        super().__init__(nom)
        self._enfants : list[Composant]= []
        
    def ajouter(self, enfant:Composant):
        self._enfants.append(enfant)
        
    def calculer_taille(self)-> int:
        taille = 0
        for enfant in self._enfants:
            taille += enfant.calculer_taille()
        return taille
    #option rapide
        #return sum(e.calculer_taille() for e in self._enfants)
    
    def nb_fichiers(self)-> int:
        return sum(e.nb_fichiers() for e in self._enfants)
    
    def afficher(self,prefixe:str ="")-> None:
        print(f"{prefixe}[{self.nom}]")
        for e in self._enfants:
            e.afficher(prefixe +"   ")
    
class Dossier(Composite): 
    pass