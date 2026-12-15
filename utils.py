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
    with open("data/journal_enquete.txt", "a") as fichier:
        fichier.write(message + "\n")

def remplacer_rapport(contenue):
    with open("data/rapport_final.txt", "w") as fichier:
        fichier.write(contenue)





