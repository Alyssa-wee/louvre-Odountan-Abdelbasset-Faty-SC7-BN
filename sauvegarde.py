import os
import utils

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
        if suavegarde[cle] is None:
            return False
    return True

def charger():
    sauvegarde = utils.charger_fichier("sauvegarde.json")
    detective = sauvegarde["detective"]
    contexte = sauvegarde["contexte"]
    verite = sauvegarde["verite"]
    return (detective, contexte, verite)
