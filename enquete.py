def trouver_personne() :
    code=str(input("Saisissez le code de votre personnage : "))
    for element in visiteurs : #on parcours le tuple visiteurs
        if element[0] == code:
            return ("visiteur", element [1], element[2])#est un tuple
        else:
            for element in employes : #on parcours le tuple employes
                if element[0] == code:
                    return ("employe", element [1], element[2])#est un tuple
                else:
                    return ("None", "None", "None")#est un tuple


def interroger(detective,code,verite,contexte):
    code=trouver_personne()
    import json
    with open("temoignage.json","r", encoding='utf-8') as f:
        donnees=json.load(f)
    for element in donnees:
        if element["code"]==code:
            donnees=True

    with open("enigmes.json","r", encoding='utf-8') as f2:
        donnees2=json.load(f2)
    for element in donnnes2:
        if "id"=="E03":
            if "type" =="voleur_unique":
                print (statut == "coupable principal")
            else:
                if "type" =="voleur_complice":
                    print (statut == "complice")
        else:
            print ("innoncent")
    import random
    import json
    with open("temoignage.json","r",encoding='utf-8') as f:
        temoignages = json.load(f)
        for element in temoignages:
            if statut == "coupable principal" or statut == "complice":
                return random.choice(personnage["coupable"])
            else:
                return random.choice(personnage["innoncent"])
        if statut == "innocent":
            micro_attitude1 = "calme"
        if statut == "coupable":
            micro_attitude2 = "nerveux"
        x=random.radint(1,10)
        if x <= 3:
            micro_attitude1, micro_attitude2 = micro_attitude2, micro_attitude1
        print("temoignage :", temoignages)
        print("micro_attitude :", micro_attitude)

    peronnes_interroges=[]
    detective = 0 #score du detective
    if code in personnes_interroges and code in visiteurs: #on utilise le tuple visiteurs
        return personnes_interroges
    else:
        personnes_interroges.apend(code)
        return personnes_interroges
        detective = detective + 5
        print ("score_detective",detective)