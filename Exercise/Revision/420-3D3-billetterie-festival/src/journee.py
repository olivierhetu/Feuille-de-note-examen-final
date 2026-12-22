class Journee:
    def __init__(self,nom):
        self.nom = nom
        self.spectacles = []
        
    def ajouter_spectacle(self, spectacle):
        self.spectacles.append(spectacle)