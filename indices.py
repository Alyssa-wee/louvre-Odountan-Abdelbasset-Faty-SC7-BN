import json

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
    implique : []
    innocente : []

    coupable = verite["coupable principal"]
    complice = verite["complice"]
    piegee = verite["innocente"]

    codes_visiteurs = []
    for visiteur in VISITEURS:
        codes_visiteurs.append(visiteur[0])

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
