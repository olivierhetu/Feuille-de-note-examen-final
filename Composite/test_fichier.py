class Dossier:
    def __init__(self,nom,contenu):
        self.nom = nom
        self.contenu = contenu
class Fichier:
    def __init__(self,nom : str,taille : int):
        self.nom = nom
        self.taille = taille
def calculer_taille_dossier(dossier: Dossier) -> int:
    #sum de la taille de ses fichier plus la taille de la taille de ses fichier
    somme =0
    for c in dossier.contenu:
        #si c est un fichier on addition sa taille avec son attribut taille
        if isinstance(c, Fichier):
            somme+= c.taille
            
            
        #si c est un dossier on calcule la taille de son dossier avec la fonction calculer =_taille_de son dossier
        elif isinstance(c, Dossier):
            somme+= calculer_taille_dossier(c)
            
            
    return somme

f1=Fichier("f1.txt", 100)

f2=Fichier("f2.txt", 200)

f3=Fichier("f1.txt", 600)

d1=Dossier ("d1",[f1,f2])