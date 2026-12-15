import os
import json
#chemin
def chemin(nom):
    return os.path.join("data",nom)

def charger_fichier(nom):
    adresse = chemin(nom)
    f = open(adresse,"r")
    f.json.load()
    f.close()

def ecrire_json(donnees,nom):
    with open(nom, "w") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=4)

def noter_au_journal(message):






