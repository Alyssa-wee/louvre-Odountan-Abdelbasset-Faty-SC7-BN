def lire_personnages(visiteur):
    import json
    with open("visiteurs.json","r", encoding='utf-8') as f1:
        donnees1 = json.load(f1)
        visiteurs = () #premier tuple vide
    for element in donnees1 :#parcourir chaque element du dictionnaire
        t1[element]= (element["code"], element["nom"], element ["role"]) #tuple de chaques personnages de visiteur.json
        visiteurs = visiteurs + (t1,)

def lire_personnages(employes):
    import json
    with open("employes.json","r", encoding='utf-8') as f2:
        donnees2 = json.load(f2)
        employes = () #deuxieme tuple vide
    for element in donnees2 : #parcourir chaque element du dictionnaire
        t2[element] = (element["code"], element ["nom"], elment["role"]) #tuple de chaques personnages de employes.json
        employes = employes + (t2,)

    personnages = visiteurs + employes #tuple global contenant le tuple de visiteur.json et le tuple de employes.json

Codes = {} #dictionnaire vide
for element in visiteurs:
    code = element[0]
    nom = element[1]
    Codes[code] = nom #Associe les codes aux noms dans le dictionnaire
for element in employes:
    code= element[0]
    nom = element[1]
    Codes[code] = nom #Associe les codes aux noms dans le dictionnaire