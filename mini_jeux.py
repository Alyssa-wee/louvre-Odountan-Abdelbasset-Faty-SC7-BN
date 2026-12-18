import utils
import random

def _charger_enigme(identifiant):
    enigmes = utils.charger_fichier("enigmes.json")

    for enigme in enigmes:
        if enigme["id"] == identifiant:
            return enigme
    return {}


def _normaliser(texte):
    texte = texte.strip()
    texte = texte.lower()
    accents = "àâäéèêëîïôöùûüçÿ"
    sans_accents = "aaaeeeeiioouuucy"
    for i in range(len(accents)):
        texte = texte.replace(accents[i], sans_accents[i])
    return texte

def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    print(enigme["titre"])
    print(enigme["question"])

    for i in range(3):
        reponse = imput("Entrez le code à trois chiffres : ")
        reponse = _normaliser(reponse)

        if reponse == enigme:
            print("Bravo ! La porte est ouverte.")
            detective["score"] += 10
            return True
         print("Code incorrect.")

    print("Vous forcez la porte avec un pied-de-biche.")
    print("Vous perdez 10 points.")
    detective["score"] -= 10
    return False

def mots_cles(detective):
    enigme = _charger_enigme("E02")
    print(enigme["titre"])
    print(enigme["texte"])

    bonne_reponse = _normaliser(enigme["reponse"])
    for i in range(3):
        reponse = input("Quel est le mot qui revient le plus souvent ? ")
        reponse = _normaliser(reponse)

        if reponse == bonne_reponse:
            print("Bravo ! Vous gagnez 10 points.")
            detective["score"] += 10
            return True

        print("Mauvaise réponse. Vous perdez 2 points.")
        detective["score"] -= 2
    print("La bonne réponse était:", enigme["reponse"])
    return False


def incoherence(detective,verite):
    enigme = _charger_enigme("E03")
    enigme_choisie = {}

    for version in enigme["versions"]:
        if version["type"] == verite["type_affaire"]:
            enigme_choisie = version

    if enigme_choisie == {}:
        return False
    print(enigme["titre"])
    print(enigme_choisie["question"])

    for lettre in enigme_choisie["choix"]:
        print(lettre, enigme_choisie["choix"][lettre])


    for i in range(3):
        reponse = input("Votre réponse (A, B ou C) : ")
        reponse = reponse.strip().upper()

        while reponse not in enigme_choisie["choix"]:
            reponse = input("Choix invalide. Réessayez : ")
            reponse = reponse.strip().upper()

        if reponse == enigme_choisie["bonne_réponse"]:
            print("Bravo ! Vous gagnez 10 points.")
            detective["score"] += 10
            return True
        print("Mauvaise réponse. Vous perdez 3 points.")
        detective["score"] -= 3

    print("La bonne réponse était :", enigme_choisie["bonne_reponse"])
    return False


def horaires(detective):
    enigme = _charger_enigme("E04")
    evenements = enigme["evenements"]
    print(enigme["titre"])
    ordre_correct = ""
    melange = []

    for evenement in evenements:
        ordre_correct = ordre_correct + evenement["lettre"]
        melange.append(evenement)

    random.shuffle(melange)

    for evenement in melange:
        print(evenement["lettre"], evenement["evenement"])

    reussi = False
    tentatives = 0

    while tentatives < 3 and not reussi:
        reponse = input("entrer les lettres dans l'ordre chronologique : ")
        reponse = reponse.strip().upper().replace(" ", "")

        if reponse == ordre_correct:
            print("Bravo ! Vous gagnez 10 points.")
            detective["score"] += 10
            reussi = True
        else:
            print("Mauvaise réponse. Vous perdez 3 points.")
            detective["score"] -= 3
            tentatives += 1

        print("Voici la chronologie correcte :")

        for evenement in evenements:
            print(evenement["heure"], evenement["evenement"])

        return reussi
