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

def _cibles(role, verite) :*
    implique : []
    innocente : []

    coupable = verite["coupable principal"]
    complice = verite["complice"]

    if role == "contournement_alarme" or if role == "temoignage_contradictoire" :
        if complice != None :
            implique.append(coupable)

    if role == "empreinte_gants" or role == "chronologie_trou" :
        implique.append()

    if role == "extrait_camera" :
        implique.append()

def cartes_trouvees(detective, verite) :
