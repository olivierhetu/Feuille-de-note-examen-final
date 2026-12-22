# main.py
from cache import Cache

cache = Cache()

csv_brut = "nom,ville\nAlice,Montréal\nBob,Québec\n"

# Première conversion — calculée
r1 = cache.convertir("csv", "json", csv_brut)
print(f"Taille du cache après 1re conversion : {cache.taille()}")

# Même conversion — récupérée du cache
r2 = cache.convertir("csv", "json", csv_brut)
print(f"Taille du cache après 2e  conversion : {cache.taille()}")
print(f"Résultats identiques : {r1 == r2}")

# Deuxième conversion différente
cache.convertir("json", "csv", r1)
print(f"Taille du cache après 3e  conversion : {cache.taille()}")

# Vider le cache
cache.vider()
print(f"Taille du cache après vider()        : {cache.taille()}")

# Format non supporté
try:
    cache.convertir("csv", "xml", csv_brut)
except ValueError as e:
    print(f"Erreur : {e}")