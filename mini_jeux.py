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