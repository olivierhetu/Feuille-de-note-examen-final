class Spectacle:
    def __init__(self, nom, scene, heure, categorie, places, prix_base,statut):
        self.nom = nom
        self.scene = scene
        self.heure = heure
        self.categorie = categorie
        self.places = places
        self.prix_base = prix_base
        self.statut = statut
        
    def __repr__(self):
        return f"Spectacle('{self.nom}', {self.heure})"
    
    def __eq__(self, autre):
        if not isinstance(autre, Spectacle):
            return False
        return self.nom == autre.nom and self.heure == autre.heure