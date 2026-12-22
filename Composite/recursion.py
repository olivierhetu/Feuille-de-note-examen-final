#option A boucle

heures=[14,12,10,8]
def sommen_heures_boucle(heurs:list):
    somme=0
    for i in heures:
        somme+=i
    return somme
print(sommen_heures_boucle(heures))

#option B recursion

heures=[12,14,10,8]
def somme_heures(heures: list):
    #premier element de la liste plus le reste
    if len(heures)==0:
        return 0
    somme_courante=heures[0] + somme_heures(heures[1:])
    return somme_courante


print(somme_heures(heures))