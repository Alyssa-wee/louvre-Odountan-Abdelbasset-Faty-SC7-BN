import json

def chemin(nom):
    return "data/" + nom

def charger_fichier(nom):
    adresse = chemin(nom)
    f = open(adresse,"r", encoding="utf-8")
    donnees = json.load(f)
    f.close()
    return donnees

def ecrire_json(donnees,nom):
    with open(nom, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=4)

def noter_au_journal(message):
    with open("data/journal_enquete.txt", "a", encoding="utf-8") as fichier:
        fichier.write(message + "\n")

def remplacer_rapport(contenu):
    with open("data/rapport_final.txt", "w", encoding="utf-8") as fichier:
        fichier.write(contenu)

def trier(scores):
    liste = []
    for code in scores:
        liste.append((code, scores[code]))

    for i in range(len(liste)):
        for j in range(i+1, len(liste)):
            if liste[j][1] > liste[i][1]:
                temp = liste[i]
                liste[i] = liste[j]
                liste[j] = temp
    return liste






