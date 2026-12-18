import utils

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