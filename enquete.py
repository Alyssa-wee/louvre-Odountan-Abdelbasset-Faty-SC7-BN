def trouver_personne() :
    code=str(input("Saisissez le code de votre personnage : "))
    for element in visiteurs : #on parcours le tuple visiteurs
        if element[0] == code:
            return ("visiteur", element [1], element[2])
        else:
            for element in employes : #on parcours le tuple employes
                if element[0] == code:
                    return ("employe", element [1], element[2])
                else:
                    return ("None", "None", "None")


def interroger(detective,code,verite,contexte):
    import def trouver_personne():
