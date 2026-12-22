class Festival:
    def __init__(self,nom):
        self.nom = nom
        self.journees = []
        
    def ajouter_journee(self, journee):
        self.journees.append(journee)