# cache.py  ← À COMPLÉTER

from fabrique import get_convertisseur

class Cache:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialiser()
        return cls._instance

    def _initialiser(self):
        self._resultats = {}
        self._coups = 0

    def convertir(self, format_entree, format_sortie, contenu) -> str:
        cle = (format_entree, format_sortie, contenu)

        if cle in self._resultats:
            self._coups += 1
            return self._resultats[cle]

        convertisseur = get_convertisseur(format_entree, format_sortie)
        resultat = convertisseur.convertir(contenu)

        self._resultats[cle] = resultat

        return resultat

    def taille(self) -> int:
        return len(self._resultats)

    def vider(self) -> None:
        self._resultats.clear()
        self._coups = 0

    def statistiques(self) -> int:
        return self._coups
