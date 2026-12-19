trouver_personne()
code=str(input("Saisissez le code de votre personnage : "))
for i in visiteurs : #on parcours le tuple visiteurs
    if code==nom[i] :
        return ("visiteur", nom[i], role[i])
    else:
        for i in employes : #o parcours le tuple employes
            if code==nom[i] :
                return ("employe", nom[i], role[i])
            else:
                return ("None", "None", "None")


def_interroger(detective,code,verité,contexte)
