import json
import random
import datetime as dt
import indices
import mini_jeux
import enquete
import utils


def entrer():
    input("Appuyez sur Entrée pour continuer ")




def _generer_partie():

    with open("data/visiteurs.json", "r", encoding="utf-8") as f:
        visiteurs = json.load(f)

    with open("data/employes.json", "r", encoding="utf-8") as f:
        employes = json.load(f)

    with open("data/objets_voles.json", "r", encoding="utf-8") as f:
        objets = json.load(f)

    types = ["voleur_unique", "voleur_complice",
             "faux_vol", "mise_en_scene"]

    type_affaire = random.choice(types)

    #2
    coupable = None

    if type_affaire != "faux_vol":
        visiteur = random.choice(visiteurs)
        coupable = visiteur["code"]

    #3
    complice = None

    if type_affaire == "voleur_complice":
        employe = random.choice(employes)
        complice = employe["code"]

    #4
    innocent = None

    if type_affaire == "mise_en_scene":

        visiteur = random.choice(visiteurs)

        while visiteur["code"] == coupable:
            visiteur = random.choice(visiteurs)

        innocent = visiteur["code"]

    #5
    scores = {}

    for visiteur in visiteurs:
        scores[visiteur["code"]] = random.randint(5, 30)

    for employe in employes:
        scores[employe["code"]] = random.randint(5, 30)

    total = 0

    for objet in objets:
        total = total + objet["valeur_estimee"]

    verite = {
        "coupable_principal": coupable,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocent,
        "vol_au_depart": total,
        "scores_de_base": scores
    }

    with open("data/verite_partie.json", "w", encoding="utf-8") as f:
        json.dump(verite, f, ensure_ascii=False, indent=4)

    return verite




def _afficher_etat(detective, verite):
    print()
    print("       Etat de l'enquête :          ")

    print("Chapitre :", detective["chapitre"])

    print("Score du detective :", detective["score"])

    with open("data/visiteurs.json", "r", encoding="utf-8") as f:
        visiteurs = json.load(f)

    with open("data/employes.json", "r", encoding="utf-8") as f:
        employes = json.load(f)

    print()
    print("Suspects identifies (", len(detective["suspects_identifies"]), "/7) :")

    for suspect in detective["suspects_identifies"]:

        for visiteur in visiteurs:
            if suspect == visiteur["code"]:
                print(visiteur["nom"], ",", end=" ")

        for employe in employes:
            if suspect == employe["code"]:
                print(employe["nom"], ",", end=" ")

    print()

    # Afficher les indices trouves
    print()
    disponibles = indices.choisir_indices(verite["type_affaire"])
    print("Indices trouves (", len(detective["indices_trouves"]),
          "/", len(disponibles), ") :")

    for indice in detective["indices_trouves"]:
        print(indice, ",", end=" ")

    print()




def _relever_indice(detective, code, verite):

    if code in indices.choisir_indices(verite["type_affaire"]) :
        if code not in detective["indices_trouves"]:
            detective["indices_trouves"].append(code)
            print("[+ indice", code, "ajouté à votre dossier]")





#chapitre 1
def _chapitre1(detective, contexte, verite):
    print("-" * 70)
    print("CHAPITRE 1 - DECOUVERTE DU VOL")
    print("-" * 70)

    print()
    print("Paris, 8 h 05. Après une nuit froide de mars.")
    print("Le téléphone sonne : c'est le directeur du musée du Louvre.")
    print("Detective", detective["nom"], ", vous devez venir en urgence !", end=" ")
    print(" Quatre bijoux de grande valeur ont disparu de la  Galerie d'Apollon au cours de la nuit.")

    with open("data/objets_voles.json", "r", encoding="utf-8") as f:
        objets = json.load(f)

    print()
    print("Liste des pièces disparues : ")

    total = 0
    for objet in objets:
        print("-", objet["id"], "-", objet["nom"], "-", objet["vitrine"], "-", objet["emplacement"], "-", objet["valeur_estimee"], "€")
        total = total + objet["valeur_estimee"]

    print()
    print("Valeur totale estimee :", total, "€")

    print()
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides,")
    print("un sas d'alarme neutralise, et un personnel sous le choc.")
    print("L'enquete commence.")

    utils.noter_au_journal("Decouverte du vol dans la Galerie d'Apollon")

    detective["chapitre"] = 2

    entrer()

#chapitre 2
def _chapitre2(detective, contexte, verite):
    print("-" * 70)
    print("CHAPITRE 2 - INSPECTION DE LA SCENE")
    print("-" * 70)

    print()
    print("La scène est bouclée, les rubalises sont déployées.")
    print("Vous examinez attentivement les vitrines :")
    print("Les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes.")
    print("Le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")
    _relever_indice(detective, "I01", verite)


    print()
    print("Seule une personne connaissant le code de maintenance a pu neutraliser le système d'alarme.")

    print()
    print("Le directeur vous rejoint près de l'entrée de la galerie.")
    print(" Nous avons sécurisé les lieux et mis les enregistrements à votre disposition. J'espère que les caméras pourront nous aider à identifier la personne responsable.")

    print()
    print("Vous devez maintenant accéder à la salle des caméras  pour consulter les enregistrements de la nuit.")

    resultat = mini_jeux.enigme_logique(detective)

    if resultat == True:
        print()
        print("Bravo ! Vous avez trouvé le bon code. La porte de la salle des caméras s'ouvre.")

    else:
        print()
        print("Le code est incorrect. Vous êtes obligé de forcer la porte.")
        print("Malgré cet échec, vous réussissez à accéder aux caméras.")

    print()
    print("Les enregistrements de la nuit sont copiés. Leur analyse demandera quelques heures.")
    print("(les images seront disponibles au chapitre 4).")

    utils.noter_au_journal("Inspection de la Galerie d'Apollon et decouverte de l'alarme neutralisee.")
    detective["chapitre"] = 3
    entrer()



def _chapitre3(detective, contexte, verite):
    print("-" * 70)
    print("CHAPITRE 3 - INTERROGATOIRES")
    print("-" * 70)

    with open("data/visiteurs.json", "r", encoding="utf-8") as f:
        visiteurs = json.load(f)

    with open("data/employes.json", "r", encoding="utf-8") as f:
        employes = json.load(f)

    with open("data/temoignages.json", "r", encoding="utf-8") as f:
        temoignages = json.load(f)

    print()
    print("Sept visiteurs étaient présents au musée durant la nuit :")

    for visiteur in visiteurs:
        print(visiteur["code"], "-", visiteur["nom"], "(", visiteur["role"], ")")

    print()
    print("Cinq employés étaient de service :")

    for employe in employes:
        print(employe["code"], "-", employe["nom"], "(", employe["role"], ")")

    print()
    print("Interrogez les personnes une à une. Tapez un code pour interroger une personne, 'aide' pour rappeler la liste ou 'suite' pour passer au chapitre suivant.")

    code = ""

    while code != "SUITE":

        code = input("Code : ")
        code = code.strip().upper()

        if code == "AIDE":
            print("Visiteurs : V01 à V07. Employés : E01 à E05.")

        elif code != "SUITE":

            personne_trouvee = False

            for personne in temoignages:

                if code == personne["code"]:
                    personne_trouvee = True

                    if code not in contexte["interrogatoires"]:

                        print()
                        print("Vous interrogez", personne["nom"] + ".")

                        if code == verite["coupable"]:
                            print(personne["nom"], "déclare :", personne["coupable"][0])
                        else:
                            print(personne["nom"], "déclare :", personne["innocent"][0])

                        print("(Micro-attitude : le témoin est calme et répond avec précision.)")

                        contexte["interrogatoires"].append(code)

                    else:
                        print("Cette personne a déjà été interrogée.")

            if personne_trouvee == False:
                print("Code inconnu. Veuillez saisir un code valide.")

    print()
    print("Avant de quitter le musée, un gardien vous remet le registre de nuit retrouvé sur une clé USB dans le bureau de la sécurité.")

    _relever_indice(detective, "I03", verite)


    print()
    resultat = mini_jeux.mots_cles(detective)

    if resultat == True:
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre reste inexploitable pour le moment.")

    _relever_indice(detective, "I05", verite)


    utils.noter_au_journal("Interrogatoires terminés et analyse du registre de présence.")
    detective["chapitre"] = 4
    entrer()



def _chapitre4(detective, contexte, verite):
    return



def _chapitre5(detective, contexte, verite):
    return


def _chapitre6(detective, contexte, verite):
    return


def debuter_enquete(detective):


    with open("data/sauvegarde.json", "r", encoding="utf-8") as f:
        sauvegarde = json.load(f)


    if sauvegarde["detective"] != None:

        reponse = input("Une ancienne partie existe. Voulez-vous la reprendre ? (oui/non) : ")

        if reponse == "oui":
            detective = sauvegarde["detective"]
            contexte = sauvegarde["contexte"]
            verite = sauvegarde["verite"]
            _afficher_etat(detective, verite)

        else:
            contexte = {"interroges": []}
            verite = _generer_partie()

    else:
        contexte = {"interroges": []}
        verite = _generer_partie()


    #choix chapitre
    while detective["chapitre"] <= 3:

        if detective["chapitre"] == 1:
            _chapitre1(detective, contexte, verite)

        elif detective["chapitre"] == 2:
            _chapitre2(detective, contexte, verite)

        elif detective["chapitre"] == 3:
            _chapitre3(detective, contexte, verite)

        elif detective["chapitre"] == 4:
            _chapitre4(detective, contexte, verite)

        elif detective["chapitre"] == 5:
            _chapitre5(detective, contexte, verite)

        elif detective["chapitre"] == 6:
            _chapitre6(detective, contexte, verite)
            detective["chapitre"] = 7






        sauvegarde = {
            "detective": detective,
            "contexte": contexte,
            "verite": verite,
            "sauvegarde_le": str(dt.datetime.today())
        }

        with open("data/sauvegarde.json", "w", encoding="utf-8") as f:
            json.dump(sauvegarde, f, indent=4, ensure_ascii=False)
    return

    sauvegarde = {
        "detective": None,
        "contexte": None,
        "verite": None,
        "sauvegarde_le": None
    }

    with open("data/sauvegarde.json", "w", encoding="utf-8") as f:
        json.dump(sauvegarde, f, indent=4, ensure_ascii=False)