import json
import random

def trouver_personne(code) :
    with open("data/visiteurs.json","r", encoding='utf-8') as f:
        visiteurs=json.load(f)
    with open("data/employes.json","r", encoding='utf-8') as f:
        employes =json.load(f)
    for element in visiteurs:
        if element["code"]== code:
            return "visiteur", element["nom"], element["role"]
    for element in employes:
        if element["code"]== code:
            return "employe", element["nom"], element["role"]

    return None, None, None


def interroger(detective,code,verite,contexte):
    categorie, nom , role = trouver_personne(code)

    if categorie == None:
        print("Code inconnu. Veuillez saisir un code valide.")
        return

    with open("data/temoignages.json","r", encoding='utf-8') as f:
        temoignages =json.load(f)
    if code == verite["coupable_principal"] or code == verite["complice"]:
        statut = "coupable"
    else:
        statut = "innocent"

    temoignage = None

    for element in temoignages:
        if element["code"] == code:
            if statut == "coupable":
                temoignage = random.choice(element["coupable"])
            else:
                temoignage = random.choice(element["innocent"])
    if temoignage == None:
        print("Temoignage indisponible.")
        return
    if statut == "innocent":
        micro_attitude = "calme"
    else:
        micro_attitude = "nerveux"

    x = random.randint(1,10)

    if x <= 3:
        if micro_attitude == "calme":
            micro_attitude = "nerveux"
        else:
            micro_attitude = "calme"

    print()
    print("Vous interrogez", nom + ",", role, "(présent(e) hier soir).")
    print(nom, "déclare : «", temoignage, "»")

    if micro_attitude == "calme":
        print("(Micro-attitude : le témoin est calme et répond avec précision.)")
    else:
        print("(Micro-attitude : le témoin semble nerveux et hésitant.)")

    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
        detective["score"] = detective["score"] + 5

    if categorie == "visiteur":
        if code not in detective["suspects_identifies"]:
            detective["suspects_identifies"].append(code)