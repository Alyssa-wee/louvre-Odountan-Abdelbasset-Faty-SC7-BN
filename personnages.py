_def_lire_personnages("visiteurs.json")
    import json
    with open("visiteurs.json","r", encoding='utf-8') as f1
        donnees1 = json.load(f1)
    p1 = () #premier tuple vide
    for element in donnees1 :#parcourir chaque element du dictionnaire
        t1[element]= (element["code"], element["nom"], element ["role"]) #tuple de chaques personnages de visiteur.json
    p1 = p1 + (t1[element],)

_def_lire_personnages("employes.json")
    import json
    with open("employes.json","r", encoding='utf-8') as f2,
        donnees2 = json.load(f2)
    p2 = () #deuxieme tuple vide
    for element in donnees2 : #parcourir chaque element du dictionnaire
        t2[element] = (element["code"], element ["nom"], elment["role"]) #tuple de chaques personnages de employes.json
    p2 = p2 + (t2[element],)

personnages = p1 + p2 #tuple global contenant le tuple de visiteur.json et le tuple de employes.json