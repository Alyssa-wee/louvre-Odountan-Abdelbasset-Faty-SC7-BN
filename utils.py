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




