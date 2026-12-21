FEUILLE DE NOTES --- 420-3D3
Programmation orientée objet et patrons de conception
Référence : Site officiel du cours
420-3D3
Document de révision séparé en deux parties : théorie et
pratique Python. Les exemples sont des modèles à adapter aux noms
et aux exigences de l'énoncé.

TABLE DES MATIÈRES
- PARTIE 1 --- THÉORIQUE
  - 1. Programmation orientée
    objet
  - 2. Relations entre objets
  - 3. Principes SOLID
  - 4. Refactoring
  - 5. Patrons de conception
  - 6. UML
  - 7. Questions pièges
- PARTIE 2 --- PRATIQUE
  - 1. Syntaxe Python essentielle
  - 2. Classes et héritage
  - 3. Classes abstraites
  - 4. Composition et délégation
  - 5. Patron Stratégie
  - 6. Patron Composite
  - 7. Patron Singleton
  - 8. Patron Fabrique
  - 9. Patron Observateur
  - 10. Récursion
  - 11. Tkinter
  - 12. Tests et débogage
  - 13. Git et GitHub
  - 14. Méthode de résolution d'un
    problème
PARTIE 1 --- THÉORIQUE
1. Programmation orientée objet
POO : façon de programmer en regroupant les données et les
comportements dans des objets.
  Terme                               Définition
  Classe                              Plan/modèle qui décrit les
attributs et méthodes des objets.

  Objet                               Instance concrète d'une classe.

  Attribut                            Donnée/propriété d'un objet.

  Méthode                             Fonction définie dans une classe.

  Constructeur                        __init__, initialise l'objet à sa
création.

  Instance                            Objet créé à partir d'une classe.

  Encapsulation                       Regrouper données et méthodes et
contrôler l'accès à l'état interne.

  Héritage                            Une classe fille reprend et
spécialise une classe parent.

  Polymorphisme                       Même appel de méthode, comportement
adapté au type réel de l'objet.
Abstraction                         Montrer les opérations essentielles
et cacher les détails
d'implémentation.
Convention d'accès Python - nom : public. - _nom : protégé par
convention (usage interne). - __nom : name mangling; accès
volontairement moins direct, mais pas une vraie sécurité.

Méthodes spéciales - __init__(self, ...) : initialise. -
__str__(self) : représentation lisible avec print(objet). -
__repr__(self) : représentation utile au débogage. - __len__(self) :
permet len(objet). - __eq__(self, autre) : comparaison avec ==. -
__new__(cls) : crée/alloue l'instance avant __init__.

self représente l'instance courante. Il permet d'accéder à ses
attributs et méthodes.

Attribut de classe vs d'instance - Attribut de classe : partagé par
toutes les instances (Classe.CONSTANTE). - Attribut d'instance :
propre à chaque objet (self.nom).

Héritage vs composition - Héritage = relation « est un » : Chien
est un Animal. - Composition = relation « possède un » : Voiture
possède un Moteur. - Préférer la composition lorsque le comportement
doit pouvoir être remplacé ou varier indépendamment.
2. Relations entre objets
  Relation                Sens                    Exemple
  Héritage                « est un »              Laboratoire hérite de
Local.

  Association             Un objet                Professeur utilise
connaît/utilise un      Cours.
autre                   

  Agrégation              « possède » faible; les Une équipe regroupe des
objets peuvent vivre    joueurs.
séparément              

  Composition             « possède » forte;      Une commande contient
cycle de vie lié au     ses lignes.
tout                    
Dépendance              Utilisation ponctuelle  Une fonction reçoit un
d'un autre objet        service en paramètre.
Polymorphisme : une liste peut contenir plusieurs sous-classes;
appeler objet.afficher() exécute la version correspondant à chaque
objet.

Délégation : un objet confie une opération à un autre objet qui
possède la responsabilité.
3. Principes SOLID
  Lettre                  Principe                À retenir
  S                       SRP --- responsabilité  Une classe = une
unique                  responsabilité
principale, une raison
de changer.

  O                       OCP --- ouvert/fermé    Ouvert à l'extension,
fermé aux modifications
du code stable.

  L                       LSP --- substitution de Une classe fille doit
Liskov                  pouvoir remplacer sa
classe parent sans
casser le programme.

  I                       ISP --- ségrégation des Plusieurs petites
interfaces              interfaces ciblées
plutôt qu'une grosse
interface imposée à
tous.
D                       DIP --- inversion des   Les modules de haut
dépendances             niveau dépendent
d'abstractions, pas de
classes concrètes.
Comment les reconnaître - Une classe lit les données, affiche
l'interface et écrit les fichiers → problème SRP. - Ajouter un type
oblige à modifier une longue série de if/elif → problème OCP. -
Une sous-classe ne respecte pas le comportement attendu du parent →
problème LSP. - Une classe doit implémenter des méthodes dont elle
n'a pas besoin → problème ISP. - Le code principal dépend
directement de nombreuses classes concrètes → problème DIP.

Exemples d'application - SRP : séparer LecteurDonnees, Afficheur
et GestionnaireLogs. - OCP : ajouter une nouvelle stratégie sans
modifier le contexte. - LSP : toutes les feuilles et tous les composites
respectent le contrat commun. - ISP : séparer Imprimable et
Scannable. - DIP : injecter une interface Strategie plutôt que
construire une stratégie concrète dans le contexte.
4. Refactoring (réusinage)
Refactoring : modifier la structure interne du code sans changer son
comportement observable.

Objectifs : - réduire la duplication; - réduire le couplage; - améliorer
la lisibilité; - séparer les responsabilités; - faciliter les tests et
les ajouts futurs.

Signaux d'un mauvais design - longues chaînes if/elif; -
méthodes/classes trop longues; - même calcul copié à plusieurs
endroits; - classe qui connaît les détails internes de nombreuses autres
classes; - ajouter une fonctionnalité oblige à modifier beaucoup de
fichiers.

Procédure : comprendre le comportement existant → identifier le
problème → choisir une abstraction → réusiner progressivement → tester
après chaque changement.
5. Patrons de conception
Un patron de conception est une solution réutilisable à un problème
fréquent de conception. Ce n'est pas du code à recopier aveuglément.
Les trois familles
  Famille                 But                     Patrons
  Créationnels            Contrôler la création   Singleton, Fabrique
des objets              

  Structurels             Organiser/assembler les Composite
objets                  
Comportementaux         Répartir les            Stratégie, Observateur
comportements et
communications
Stratégie (Strategy) --- comportemental
Problème : plusieurs variantes d'un algorithme et des if/elif
partout.

Solution : chaque algorithme est une classe séparée qui respecte la
même interface. Le contexte possède une stratégie et lui délègue le
travail.
- Le contexte a un comportement.
- La stratégie peut être changée à l'exécution.
- Favorise la composition plutôt qu'une sous-classe par comportement.
- Exemples : modes de tri, calcul de rabais, comportement d'un ennemi.
Composite --- structurel
Problème : traiter différemment un élément simple et un groupe
d'éléments.

Solution : une interface commune est implémentée par : - Feuille
: élément simple, ne contient pas d'enfants. - Composite : contient
une liste de composants et délègue les opérations à ses enfants. -
Composant : contrat commun aux feuilles et composites.

Permet de traiter uniformément une feuille ou un groupe. Les composites
peuvent être imbriqués en arbre. Les opérations utilisent souvent la
récursion.

Exemples : dossiers/fichiers, playlist/chansons,
programme/cours/sessions.
Singleton --- créationnel
But : garantir une seule instance partagée d'une classe et fournir
un point d'accès commun.
- L'instance est conservée dans un attribut de classe.
- __new__ contrôle la création.
- __init__ peut être rappelé à chaque appel de Classe() :
  attention à ne pas réinitialiser les données à chaque fois.
- Exemples : configuration partagée, journalisation.
- À utiliser seulement si une instance unique est réellement
  nécessaire.
Fabrique (Factory) --- créationnel
Problème : le code client construit directement plusieurs classes
concrètes et contient des if/elif pour choisir laquelle créer.

Solution : une fonction/méthode fabrique centralise la création et
retourne un objet respectant une interface commune.
- Le client demande un type; la fabrique choisit la classe.
- Retourne un objet, pas une classe.
- Type inconnu : lever ValueError.
- La fabrique simplifie le code client, mais une fabrique avec une
  cascade if/elif doit elle-même évoluer lorsqu'on ajoute un type.
Observateur (Observer) --- comportemental
But : relation un-à-plusieurs. Lorsqu'un sujet change d'état, il
notifie ses observateurs inscrits.
- Sujet : conserve les observateurs, permet ajouter, retirer,
  notifier.
- Observateur : respecte une méthode commune, par exemple
  actualiser.
- Le sujet ne doit pas dépendre des classes concrètes des
  observateurs.
- Exemples : notifications, événements d'interface, abonnés à un flux.
Comparaison rapide des patrons
  Besoin dans l'énoncé                Patron
  Changer l'algorithme/comportement   Stratégie
d'un objet pendant l'exécution      

  Manipuler de la même façon un       Composite
élément et un groupe imbriqué       

  Une seule instance partagée         Singleton

  Centraliser la création de          Fabrique
plusieurs types d'objets            
Avertir plusieurs objets lorsqu'un  Observateur
état change
Ne pas confondre - Stratégie = choisir/remplacer un comportement. -
Fabrique = choisir/créer un type d'objet. - Singleton = limiter le
nombre d'instances à une. - Composite = organiser des objets en arbre. -
Observateur = diffuser une notification à plusieurs abonnés.
6. UML
Classe UML : rectangle en trois sections : 1. Nom de classe. 2.
Attributs. 3. Méthodes.

Visibilité - + public - - privé - # protégé

Relations - Héritage : ligne continue avec triangle vide vers le
parent. - Association : ligne entre classes. - Agrégation : losange vide
du côté du tout. - Composition : losange plein du côté du tout. -
Dépendance : flèche pointillée. - Multiplicité : 1, 0..1, *,
1..*.

Composite UML - Composant abstrait. - Feuille hérite de
Composant. - Composite hérite de Composant. - Composite contient
0..* composants.

Stratégie UML - Contexte possède une Strategie. - Les stratégies
concrètes héritent/implémentent Strategie.
7. Questions pièges à retenir
- Une classe abstraite sert à définir un contrat; elle ne peut pas
  être instanciée directement.
- Une feuille Composite ne possède pas de liste d'enfants.
- Un composite contient des composants, pas seulement un type concret
  de feuille.
- Un Singleton doit initialiser son état une seule fois, pas
  réinitialiser ses données à chaque appel.
- Stratégie permet de remplacer le comportement d'un contexte
  existant.
- Fabrique centralise la création; elle ne sert pas à changer
  l'algorithme d'un objet.
- Observer : le sujet connaît le contrat des observateurs, pas
  nécessairement leurs classes concrètes.
- LSP : on doit pouvoir utiliser une sous-classe partout où le parent
  est attendu.
- is compare l'identité de deux objets; == compare leur égalité.
- __new__ crée l'instance; __init__ l'initialise.
- Une méthode abstraite doit être implémentée par une classe concrète
  avant de pouvoir l'instancier.
PARTIE 2 --- PRATIQUE PYTHON
1. Syntaxe Python essentielle
# Affichage et f-string
nom = "Salle B-107"
capacite = 30
print(f"{nom} : {capacite} places")

# Condition
if capacite >= 30:
    print("Grande salle")
else:
    print("Petite salle")

# Boucle
for salle in salles:
    print(salle)

# Liste
salles = ["B-107", "A-210"]
salles.append("C-305")
salles.remove("A-210")
print(len(salles))

# Dictionnaire
cours = {"code": "3D3", "salle": "B-107"}
print(cours["code"])
cours["prof"] = "Terriault"
for cle, valeur in cours.items():
    print(cle, valeur)

# Fonction avec retour
def peut_accueillir(capacite, nb_etudiants):
    return capacite >= nb_etudiants

# Valeur par défaut
def saluer(nom="Étudiant"):
    print(f"Bonjour {nom}")

# Import d'un autre fichier
from models.salle import Salle
import math
À connaître - return renvoie une valeur; print affiche
seulement. - append(x) ajoute à la fin d'une liste. - len(x) donne
le nombre d'éléments. - isinstance(obj, Classe) vérifie le type. -
super() appelle une méthode de la classe parent. - try/except permet
de gérer une erreur. - raise ValueError("message") déclenche une
erreur de valeur invalide. - self.liste = [] doit être dans __init__
pour que chaque instance ait sa propre liste.
2. Classes et héritage
class Local:
    def __init__(self, numero: str, capacite: int):
        self.numero = numero
        self.capacite = capacite

    def type_local(self):
        return "Local"

    def peut_accueillir(self, nb_etudiants: int) -> bool:
        return self.capacite >= nb_etudiants

    def __str__(self):
        return f"Local {self.numero} | Capacité : {self.capacite}"


class Laboratoire(Local):
    def __init__(self, numero, capacite, logiciels):
        super().__init__(numero, capacite)
        self.logiciels = logiciels

    def type_local(self):
        return "Laboratoire"

    def __str__(self):
        return super().__str__() + f" | Logiciels : {', '.join(self.logiciels)}"


local = Local("B-107", 30)
lab = Laboratoire("C-305", 25, ["Python", "VS Code"])

print(local)
print(lab)
print(lab.type_local())
print(lab.peut_accueillir(20))
Surcharge/redéfinition : une classe fille redéfinit une méthode
héritée avec sa propre version.

Polymorphisme
locaux = [
    Local("B-107", 30),
    Laboratoire("C-305", 25, ["Python"])
]

for local in locaux:
    print(local)  # appelle le __str__ du type réel
3. Classes abstraites (ABC)
Une classe abstraite définit un contrat. Elle ne peut pas être
instanciée tant que ses méthodes abstraites ne sont pas implémentées.
from abc import ABC, abstractmethod

class Composant(ABC):
    @abstractmethod
    def calculer(self):
        pass

class Element(Composant):
    def __init__(self, valeur):
        self.valeur = valeur

    def calculer(self):
        return self.valeur

# x = Composant()  # Erreur : classe abstraite
x = Element(10)
print(x.calculer())
À retenir - from abc import ABC, abstractmethod -
class MaClasse(ABC): - @abstractmethod juste avant la méthode. - Une
classe concrète doit implémenter toutes les méthodes abstraites.
4. Composition et délégation
class Moteur:
    def demarrer(self):
        return "Moteur démarré"

class Voiture:
    def __init__(self, moteur):
        self.moteur = moteur  # Voiture A UN moteur

    def demarrer(self):
        return self.moteur.demarrer()  # délégation

voiture = Voiture(Moteur())
print(voiture.demarrer())
Injection de dépendance : fournir l'objet nécessaire par le
constructeur ou un paramètre, au lieu de le créer directement dans la
classe.
5. Patron Stratégie
Structure à adapter : 1. Interface/ABC Strategie. 2. Plusieurs
stratégies concrètes. 3. Contexte qui reçoit une stratégie. 4. Méthode
pour remplacer la stratégie.
from abc import ABC, abstractmethod

class Strategie(ABC):
    @abstractmethod
    def calculer(self, montant):
        pass

class RabaisAucun(Strategie):
    def calculer(self, montant):
        return montant

class RabaisEtudiant(Strategie):
    def calculer(self, montant):
        return montant * 0.90

class RabaisVIP(Strategie):
    def calculer(self, montant):
        return montant * 0.80


class Panier:
    def __init__(self, strategie: Strategie):
        self.strategie = strategie

    def set_strategie(self, strategie):
        self.strategie = strategie

    def total(self, montant):
        return self.strategie.calculer(montant)


panier = Panier(RabaisEtudiant())
print(panier.total(100))  # 90.0

panier.set_strategie(RabaisVIP())
print(panier.total(100))  # 80.0
Patron à repérer : plusieurs façons de faire la même opération et
possibilité de changer la méthode sans modifier le contexte.
6. Patron Composite
Structure type - Composant abstrait : méthodes communes. - Feuille :
élément simple. - Composite : contient list[Composant], ajoute/retire
des enfants et délègue les calculs.
from abc import ABC, abstractmethod

class ComposantAudio(ABC):
    @abstractmethod
    def duree_totale(self) -> float:
        pass

    @abstractmethod
    def nombre_pistes(self) -> int:
        pass


class Chanson(ComposantAudio):
    def __init__(self, nom, artiste, duree):
        self.nom = nom
        self.artiste = artiste
        self.duree = duree

    def duree_totale(self):
        return self.duree

    def nombre_pistes(self):
        return 1


class Playlist(ComposantAudio):
    def __init__(self, nom):
        self.nom = nom
        self._enfants: list[ComposantAudio] = []

    def ajouter(self, composant: ComposantAudio):
        self._enfants.append(composant)

    def retirer(self, composant: ComposantAudio):
        self._enfants.remove(composant)

    def duree_totale(self):
        return sum(enfant.duree_totale() for enfant in self._enfants)

    def nombre_pistes(self):
        return sum(enfant.nombre_pistes() for enfant in self._enfants)


chanson1 = Chanson("Intro", "Groupe A", 120.0)
chanson2 = Chanson("Final", "Groupe A", 180.0)

album = Playlist("Album")
album.ajouter(chanson1)
album.ajouter(chanson2)

playlist = Playlist("Favoris")
playlist.ajouter(album)  # Composite imbriqué
playlist.ajouter(Chanson("Bonus", "Groupe B", 60.0))

print(playlist.duree_totale())   # 360.0
print(playlist.nombre_pistes())  # 3
Important pour un exercice Composite - Le type de la liste est
l'interface commune : list[ComposantAudio]. - La feuille ne possède
pas _enfants. - Le composite peut contenir feuilles ET autres
composites. - Le calcul du composite délègue aux enfants; pas de
isinstance nécessaire pour distinguer chaque type. - La récursion se
fait naturellement si un enfant est lui-même un composite. - Les
méthodes communes doivent avoir la même signature dans toutes les
classes.

Patron général pour un autre contexte
class Composant(ABC):
    @abstractmethod
    def operation(self):
        pass

class Feuille(Composant):
    def operation(self):
        return 1

class Groupe(Composant):
    def __init__(self):
        self._enfants: list[Composant] = []

    def ajouter(self, enfant):
        self._enfants.append(enfant)

    def operation(self):
        return sum(enfant.operation() for enfant in self._enfants)
7. Patron Singleton
Version simple avec __new__
class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.parametres = {}
        return cls._instance


a = Config()
a.parametres["theme"] = "sombre"

b = Config()
print(a is b)                 # True
print(b.parametres["theme"])  # sombre
Points importants - _instance est un attribut de classe. -
__new__ crée l'objet seulement si _instance is None. -
super().__new__(cls) crée l'instance. - Retourner toujours
cls._instance. - Initialiser l'état partagé seulement lors de la
première création. - Attention : si __init__ réinitialise les données,
il sera appelé à chaque Config() et effacera potentiellement l'état.

Attribut de classe / instance
class Exemple:
    PARTAGE = "commun"

    def __init__(self, nom):
        self.nom = nom  # propre à chaque instance
8. Patron Fabrique (Factory)
Version avec dictionnaire de classes
class Chanson:
    def __init__(self, nom, artiste, duree):
        self.nom = nom
        self.artiste = artiste
        self.duree = duree

class Album:
    def __init__(self, nom, artiste):
        self.nom = nom
        self.artiste = artiste

class Playlist:
    def __init__(self, nom):
        self.nom = nom


def creer_composant(type_composant: str, donnees: dict):
    fabriques = {
        "chanson": Chanson,
        "album": Album,
        "playlist": Playlist
    }

    classe = fabriques.get(type_composant.lower())

    if classe is None:
        raise ValueError(f"Type inconnu : {type_composant}")

    return classe(**donnees)


chanson = creer_composant(
    "chanson",
    {"nom": "Intro", "artiste": "Groupe A", "duree": 120.0}
)

album = creer_composant(
    "album",
    {"nom": "Album 1", "artiste": "Groupe A"}
)

playlist = creer_composant("playlist", {"nom": "Favoris"})
À retenir - fabriques associe un nom à une classe. - get()
récupère la classe ou None. - classe(**donnees) décompose le
dictionnaire en arguments nommés. - return retourne l'instance
créée. - ValueError si le type n'existe pas. - **donnees exige que
les clés correspondent aux paramètres du constructeur.

Version simple avec if/elif
def creer_objet(type_objet, donnees):
    if type_objet == "a":
        return TypeA(**donnees)
    elif type_objet == "b":
        return TypeB(**donnees)
    else:
        raise ValueError("Type inconnu")
9. Patron Observateur (Observer)
class Observateur:
    def actualiser(self, message):
        raise NotImplementedError

class Utilisateur(Observateur):
    def __init__(self, nom):
        self.nom = nom

    def actualiser(self, message):
        print(f"{self.nom} reçoit : {message}")


class Sujet:
    def __init__(self):
        self._observateurs = []

    def ajouter(self, observateur):
        self._observateurs.append(observateur)

    def retirer(self, observateur):
        self._observateurs.remove(observateur)

    def notifier(self, message):
        for observateur in self._observateurs:
            observateur.actualiser(message)


sujet = Sujet()
sujet.ajouter(Utilisateur("Alex"))
sujet.ajouter(Utilisateur("Sam"))
sujet.notifier("Nouvelle notification")
À retenir : le sujet gère une liste d'abonnés et appelle leur
méthode commune. Le sujet ne doit pas connaître les détails des classes
concrètes.
10. Récursion
Une fonction récursive s'appelle elle-même.

Deux éléments obligatoires 1. Cas de base : arrête les appels. 2.
Cas récursif : réduit le problème.
def factorielle(n):
    if n <= 1:       # cas de base
        return 1
    return n * factorielle(n - 1)

print(factorielle(5))  # 120
Parcourir un arbre Composite
def afficher(composant, niveau=0):
    print("  " * niveau + composant.nom)

    if hasattr(composant, "_enfants"):
        for enfant in composant._enfants:
            afficher(enfant, niveau + 1)
Erreurs fréquentes - oublier le cas de base; - ne jamais rapprocher
l'argument du cas de base; - oublier return devant l'appel récursif; -
provoquer une récursion infinie.
11. Interface graphique Tkinter
import tkinter as tk

fenetre = tk.Tk()
fenetre.title("Gestion des salles")
fenetre.geometry("400x250")

label = tk.Label(fenetre, text="Salle B-107")
label.pack(pady=10)

champ = tk.Entry(fenetre)
champ.pack()

def afficher():
    valeur = champ.get()
    label.config(text=f"Salle : {valeur}")

bouton = tk.Button(fenetre, text="Valider", command=afficher)
bouton.pack(pady=10)

bouton_quitter = tk.Button(fenetre, text="Quitter", command=fenetre.destroy)
bouton_quitter.pack()

fenetre.mainloop()
Widgets courants - Tk() : fenêtre principale. - Label : texte. -
Button : bouton. - Entry : champ de saisie. - Text : zone de texte
multiligne. - Frame : conteneur. - Listbox : liste. - Checkbutton
: case à cocher. - Radiobutton : choix unique. - pack(), grid(),
place() : gestion de la disposition. - mainloop() : boucle
d'événements.

Événements - command=ma_fonction : passer la fonction sans
parenthèses. - command=ma_fonction() : exécute immédiatement; souvent
une erreur pour un bouton. - champ.get() : lire la saisie. -
label.config(text="...") : modifier le texte. - fenetre.destroy() :
fermer la fenêtre. - fenetre.after(1000, fonction) : appeler une
fonction après 1000 ms.

Afficher plusieurs objets
for cours in cours_du_jour:
    texte = f"{cours['code']} | {cours['salle']} | {cours['prof']}"
    tk.Label(fenetre, text=texte).pack()
12. Tests unitaires et débogage
Pourquoi tester ? Vérifier qu'une petite unité de code donne le
résultat attendu et détecter les régressions après un refactoring.
import unittest

def addition(a, b):
    return a + b

class TestAddition(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(addition(2, 3), 5)

    def test_zero(self):
        self.assertEqual(addition(0, 0), 0)

if __name__ == "__main__":
    unittest.main()
Assertions courantes - assertEqual(a, b) : égalité. -
assertNotEqual(a, b) : différence. - assertTrue(x) /
assertFalse(x). - assertIs(a, b) : même instance. -
assertIsNone(x). - assertRaises(ValueError) : vérifie qu'une erreur
est levée.

Tests à faire pour les patrons - Stratégie : chaque stratégie donne
le résultat attendu; changer de stratégie change le résultat. -
Composite : feuille seule, composite vide, plusieurs enfants, composites
imbriqués. - Singleton : a is b doit être True; l'état reste
partagé. - Fabrique : chaque type crée la bonne classe; type inconnu
lève ValueError. - Observateur : tous les abonnés reçoivent la
notification; un abonné retiré ne la reçoit plus.
13. Git et GitHub
# Vérifier le statut
git status

# Ajouter les changements
git add .

# Créer un commit
git commit -m "Ajout du patron Composite"

# Envoyer vers GitHub
git push

# Récupérer les changements
git pull

# Créer une branche
git branch feature/composite

# Changer de branche
git switch feature/composite

# Créer et changer de branche
git switch -c feature/factory

# Fusionner une branche dans la branche courante
git merge feature/composite

# Voir les branches
git branch
Workflow courant 1. git status 2. git switch -c feature/nom 3.
Modifier et tester les fichiers. 4. git add . 5.
git commit -m "Description" 6. git push -u origin feature/nom 7.
Créer une Pull Request sur GitHub ou fusionner selon les consignes.

Attention : vérifier la branche avant de travailler (git branch),
faire des commits réguliers et ne pas envoyer de fichiers temporaires ou
secrets.
14. Méthode de résolution d'un problème
1. Lire l'énoncé et identifier les classes, attributs, méthodes et
   résultats attendus.
2. Repérer le problème de conception : duplication, if/elif,
   couplage, responsabilités multiples, hiérarchie imbriquée.
3. Choisir le patron selon le besoin :
   - comportement interchangeable → Stratégie;
   - arbre partie/tout → Composite;
   - instance unique → Singleton;
   - création centralisée → Fabrique;
   - notification d'abonnés → Observateur.
4. Définir le contrat commun (ABC/interface) avant les classes
   concrètes.
5. Implémenter une classe à la fois.
6. Tester les cas normaux, limites et erreurs.
7. Vérifier que le code existant fonctionne encore.
8. Faire un commit Git.
Checklist Composite - \(\) Classe abstraite commune avec les
méthodes nécessaires. - \(\) Feuille et composite héritent du
composant. - \(\) La feuille implémente les opérations sans liste
d'enfants. - \(\) Le composite stocke list[Composant]. - \(\)
Ajouter/retirer des enfants. - \(\) Les opérations du composite
délèguent aux enfants. - \(\) Les composites imbriqués fonctionnent. -
\(\) Aucun test spécial du type concret n'est nécessaire pour calculer.

Checklist Fabrique - \(\) Fonction
creer_composant(type, donnees). - \(\) Chaque type reconnu retourne
la bonne instance. - \(\) Utilisation de **donnees si l'énoncé
fournit un dictionnaire. - \(\) Type inconnu → ValueError. - \(\) Le
code client utilise la fabrique plutôt que les constructeurs directs.

Checklist Singleton - \(\) _instance = None au niveau de la
classe. - \(\) __new__ crée l'objet uniquement si nécessaire. - \(\)
Retourne toujours la même instance. - \(\) Les données ne sont pas
réinitialisées lors des appels suivants.
Sources du cours
- Page principale ---
  420-3D3
- Révision Python, POO et
  GUI
- Programmation orientée objet
  avancée
- Principes
  SOLID
- Patron
  Stratégie
- Patron
  Composite
- Patron
  Singleton
- Patron
  Fabrique
- Catégories de
  patrons
- Examen formatif ---
  Théorie
- Examen formatif ---
  Pratique
Cette feuille est une synthèse de révision. En cas de différence,
l'énoncé de l'exercice et les consignes de l'enseignant ont priorité.