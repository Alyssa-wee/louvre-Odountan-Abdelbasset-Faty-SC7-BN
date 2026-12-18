import json
import random
import os


def entrer():
    input("Appuyez sur Entrée pour continuer ")




def _generer_partie():

    with open("data/visiteurs.json", "r", encoding="utf-8") as f:
        visiteurs = json.load(f)

    with open("data/employes.json", "r", encoding="utf-8") as f:
        employes = json.load(f)

    with open("data/objets_voles.json", "r", encoding="utf-8") as f:
        objets = json.load(f)

    types = ["voleur_unique", "voleur_complice",
             "faux_vol", "mise_en_scene"]

    type_affaire = random.choice(types)

    #2
    coupable = None

    if type_affaire != "faux_vol":
        visiteur = random.choice(visiteurs)
        coupable = visiteur["code"]

    #3
    complice = None

    if type_affaire == "voleur_complice":
        employe = random.choice(employes)
        complice = employe["code"]

    #4
    innocent = None

    if type_affaire == "mise_en_scene":

        visiteur = random.choice(visiteurs)

        while visiteur["code"] == coupable:
            visiteur = random.choice(visiteurs)

        innocent = visiteur["code"]

    #5
    scores = {}

    for visiteur in visiteurs:
        scores[visiteur["code"]] = random.randint(0, 100)

    for employe in employes:
        scores[employe["code"]] = random.randint(0, 100)

    total = 0

    for objet in objets:
        total = total + objet["valeur_estimee"]

    verite = {
        "coupable_principal": coupable,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocent": innocent,
        "vol_au_depart": total,
        "scores_de_base": scores
    }

    with open("data/verite_partie.json", "w", encoding="utf-8") as f:
        json.dump(verite, f, ensure_ascii=False, indent=4)

    return verite




def _afficher_etat(detective, verite):
    print()
    print("       Etat de l'enquête :          ")

    print("Chapitre :", detective["chapitre"])

    print("Score du detective :", detective["score"])

    with open("data/visiteurs.json", "r", encoding="utf-8") as f:
        visiteurs = json.load(f)

    with open("data/employes.json", "r", encoding="utf-8") as f:
        employes = json.load(f)

    print()
    print("Suspects identifies (", len(detective["suspects_identifies"]), "/7) :")

    for suspect in detective["suspects_identifies"]:

        for visiteur in visiteurs:
            if suspect == visiteur["code"]:
                print(visiteur["nom"], ",", end=" ")

        for employe in employes:
            if suspect == employe["code"]:
                print(employe["nom"], ",", end=" ")

    print()

    # Afficher les indices trouves
    print()
    print("Indices trouves (", len(detective["indices_trouves"]), "/7) :")

    for indice in detective["indices_trouves"]:
        print(indice, ",", end=" ")

    print()




def _relever_indice(detective, code, verite):
    if code in




def _chapitre1(detective, contexte, verite):



def _chapitre2(detective, contexte, verite):