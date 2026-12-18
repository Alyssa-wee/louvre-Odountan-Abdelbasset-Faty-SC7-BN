import os
import utils
import time

def verifier():
    fichier = utils.chemin("sauvegarde.json")

    if not os.path.exists(fichier):
        return False
    with open(fichier, "r", encoding="utf-8") as f:
        contenu = f.read()

    if contenu.strip() == "":
        return False
    sauvegarde = utils.charger_fichier("sauvegarde.json")

    if type(sauvegarde) != dict:
        return False

    for cle in ["detective", "contexte", "verite"]:
        if cle not in sauvegarde:
            return False
        if sauvegarde[cle] is None:
            return False
    return True

def charger():
    sauvegarde = utils.charger_fichier("sauvegarde.json")
    detective = sauvegarde["detective"]
    contexte = sauvegarde["contexte"]
    verite = sauvegarde["verite"]
    return (detective, contexte, verite)

def sauvegarder(detective, contexte, verite):
    date_heure = time.strftime("%d/%m/%Y %H:%M:%S")

    sauvegarde = {
        "detective": detective,
        "contexte": contexte,
        "verite": verite,
        "sauvegarde_le": date_heure
    }
    utils.ecrire_json(sauvegarde,utils.chemin("sauvegarde.json"))


def effacer():
    sauvegarde = {
        "detective": None,
        "contexte": None,
        "verite": None,
        "sauvegarde_le": None
    }
    utils.ecrire_json(sauvegarde,utils.chemin("sauvegarde.json"))