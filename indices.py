import utils

def choisir_indices(type_affaire) :
    indices = []
    if type_affaire == "faux_vol" :
        indices = ["I01", "I07", "I09", "I10"]
    else :
        indices = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
        if type_affaire == "mise_en_scene" :
            indices.append("I08")

    return indices




def _cibles(role, verite) :
    implique = []
    innocente = []

    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piegee = verite["innocente"]

    codes_visiteurs = []
    for code in verite["scores_de_base"]:
        if code[0] == "V":
            codes_visiteurs.append(code)

    if role == "contournement_alarme" or role == "temoignage_contradictoire" :
        if complice != None :
            cible = complice
        else:
            cible = coupable
        if cible != None:
            implique.append(cible)

    elif role == "empreinte_gants" or role == "chronologie_trou":
        if coupable != None:
            implique.append(coupable)

    elif role == "extrait_camera":

        if verite["type_affaire"] == "mise_en_scene":
            if piegee != None:
                implique.append(piegee)
        else:
            if coupable != None:
                implique.append(coupable)

    elif role == "mise_en_scene":

        if piegee != None:
            implique.append(piegee)

    elif role == "alibi_solide":

        for visiteur in codes_visiteurs:
            if visiteur != coupable and visiteur != piegee:
                innocente.append(visiteur)

    elif role == "faux_vol":

        for visiteur in codes_visiteurs:
            innocente.append(visiteur)

    return implique, innocente





def cartes_trouvees(detective, verite) :
    indices = utils.charger_fichier("indices.json")

    cartes = []
    for indice in indices :
        if indice["id"] in detective["indices_trouves"] :
            implique, innocente = _cibles(indice["role"], verite)

            indice["implique"] = implique
            indice["innocente"] = innocente

            cartes.append(indice)

    return cartes





def analyser(detective,verite) :
    scores = {}

    for personne in verite["scores_de_base"]:
        scores[personne] = verite["scores_de_base"][personne]

    cartes = cartes_trouvees(detective, verite)

    for carte in cartes:

        for personne in carte["implique"]:

            if personne in scores:
                scores[personne] = scores[personne] + 15

        for personne in carte["innocente"]:

            if personne in scores:
                scores[personne] = scores[personne] - 20

    for personne in scores:

        if scores[personne] > 100:
            scores[personne] = 100

        elif scores[personne] < 0:
            scores[personne] = 0

    hypotheses = []

    for personne in scores:

        score = scores[personne]

        if score >= 70:
            hypotheses.append(personne + " est tres suspect. Concentre tes recherches sur lui.")

        elif score >= 45:
            hypotheses.append(personne + " est suspect. Tu devrais l'interroger en priorité.")

        elif score <= 10:
            hypotheses.append(personne + " est presque innocente.")

    detective["hypotheses"] = hypotheses

    return scores

def afficher_cartes(detective,verite):
    cartes = cartes_trouvees(detective,verite)
    for carte in cartes:
        print("Identifiant :", carte["id"])
        print("Titre :", carte["titre"])
        print("Description :", carte["description"])
        print("Personnes impliquées :", carte["implique"])
        print("Personnes innocentées :", carte["innocente"])
        print()



def afficher_scores(scores):

    personnes = []

    for personne in scores:
        personnes.append(personne)

    for i in range(len(personnes)):
        for j in range(i + 1, len(personnes)):

            if scores[personnes[j]] > scores[personnes[i]]:
                temporaire = personnes[i]
                personnes[i] = personnes[j]
                personnes[j] = temporaire

    for personne in personnes:
        print(personne, ":", scores[personne], "/100")


def afficher_cartes(detective, verite):
    cartes = cartes_trouvees(detective, verite)

    for carte in cartes:
        print("Indice :", carte["titre"])
        print(carte["texte"])
        print("Personnes impliquées :", carte["implique"])
        print("Personnes innocentes :", carte["innocente"])
