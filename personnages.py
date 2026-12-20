import json

def _lire_personnages(nom_fichier):
    with open("data/" + nom_fichier, "r", encoding='utf-8') as f:
        donnees = json.load(f)

    personnages = ()

    for element in donnees:
        t = (element["code"], element["nom"], element ["role"])
        personnages = personnages + (t,)

    return personnages

VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")

CODES = {}

for element in VISITEURS:
    code = element[0]
    nom = element[1]
    CODES[code] = nom

for element in EMPLOYES:
    code = element[0]
    nom = element[1]
    CODES[code] = nom