# main.py

from journal import Journal

class Config:
    _instance = None  # mémorise l'instance unique

    def __new__(cls):

        if cls._instance is None:
            # Première fois : on crée vraiment l'objet
            cls._instance = super().__new__(cls)
            # On initialise ici, pas dans __init__
            cls._instance._initialiser()
        return cls._instance  # toutes les fois : même objet

    def _initialiser(self):
        self._journal = Journal()
    def get_journal(self) -> Journal:
        return self._journal
        
# Module de conversion
def convertir_fichier(nom: str) -> None:
    journal = Config().get_journal()
    journal.enregistrer(f"Début de la conversion : {nom}")
    # ... conversion ...
    journal.enregistrer(f"Conversion réussie : {nom}")

# Module de validation
def valider_fichier(nom: str) -> bool:
    journal = Config().get_journal()
    journal.enregistrer(f"Validation de {nom}")
    return True

# Programme principal
convertir_fichier("rapport.csv")
valider_fichier("rapport.csv")

# On veut consulter tout le journal ici
journal = Config().get_journal()
print(f"Nombre de messages enregistrés : {journal.nb_messages()}")
journal.afficher()