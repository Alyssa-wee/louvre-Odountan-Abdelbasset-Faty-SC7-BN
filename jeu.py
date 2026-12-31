import json
import random
import indices
import mini_jeux
import enquete
import utils
import sauvegarde


def entrer():
    input("Appuyez sur Entrée pour continuer ")




def _generer_partie():

    with open("data/visiteurs.json", "r", encoding="utf-8") as f:
        visiteurs = json.load(f)

    with open("data/employes.json", "r", encoding="utf-8") as f:
        employes = json.load(f)

    with open("data/objects_voles.json", "r", encoding="utf-8") as f:
        objets = json.load(f)

    types = ["voleur_unique", "voleur_complice",
             "faux_vol", "mise_en_scene"]

    type_affaire = random.choice(types)


    coupable = None

    if type_affaire != "faux_vol":
        visiteur = random.choice(visiteurs)
        coupable = visiteur["code"]


    complice = None

    if type_affaire == "voleur_complice":
        employe = random.choice(employes)
        complice = employe["code"]


    innocent = None

    if type_affaire == "mise_en_scene":

        visiteur = random.choice(visiteurs)

        while visiteur["code"] == coupable:
            visiteur = random.choice(visiteurs)

        innocent = visiteur["code"]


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
    print("Etat de l'enquête :")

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


    print()
    disponibles = indices.choisir_indices(verite["type_affaire"])
    print("Indices trouves (", len(detective["indices_trouves"]), "/", len(disponibles), ") :")
    for indice in detective["indices_trouves"]:
        print(indice, ",", end=" ")

    print()




def _relever_indice(detective, code, verite):

    if code in indices.choisir_indices(verite["type_affaire"]) :
        if code not in detective["indices_trouves"]:
            detective["indices_trouves"].append(code)
            print("[+ indice", code, "ajouté à votre dossier]")






def _chapitre1(detective, contexte, verite):
    print("-" * 70)
    print("CHAPITRE 1 - DECOUVERTE DU VOL")
    print("-" * 70)

    print()
    print("Paris, 8 h 05. Après une nuit froide de mars.")
    print("Le téléphone sonne : c'est le directeur du musée du Louvre.")
    print("Detective", detective["nom"], ", vous devez venir en urgence !")
    print(" Quatre bijoux de grande valeur ont disparu de la  Galerie d'Apollon au cours de la nuit.")

    with open("data/objects_voles.json", "r", encoding="utf-8") as f:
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
            enquete.interroger(detective, code, verite, contexte)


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

    print("-" * 70)
    print("CHAPITRE 4 - ANALYSE DES INDICES")
    print("-" * 70)

    print()
    print("Le laboratoire et le service vidéo viennent de terminer leurs analyses.")
    print("De nouveaux éléments viennent compléter votre dossier.")

    _relever_indice(detective, "I02", verite)
    _relever_indice(detective, "I06", verite)

    if verite["type_affaire"] == "mise_en_scene":
        _relever_indice(detective, "I08", verite)

    if "I02" not in detective["indices_trouves"]:
        detective["indices_trouves"].append("I02")

    if "I06" not in detective["indices_trouves"]:
        detective["indices_trouves"].append("I06")

    if verite["type_affaire"] == "mise_en_scene":
        if "I08" not in detective["indices_trouves"]:
            detective["indices_trouves"].append("I08")



    print()
    print("Vous examinez maintenant les cartes des indices disponibles.")

    with open("data/indices.json", "r", encoding="utf-8") as f:
        indices = json.load(f)

    for indice in indices:
        if indice["id"] in detective["indices_trouves"]:
            print()
            print(indice["titre"])
            print(indice["texte"])

    print()
    print("En recoupant les informations, vous remarquez certaines contradictions.")
    print("Vous devez maintenant identifier l'incohérence.")

    resultat = mini_jeux.incoherence(detective, verite)

    if resultat == True:
        print("Bonne analyse ! Vous avez identifié l'incohérence.")
    else:
        print("Vous n'avez pas identifié la bonne incohérence.")

    print()
    print("Vous confrontez les indices aux informations recueillies.")
    print("Les scores de suspicion sont maintenant recalculés.")

    scores = {}

    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]

    for indice in detective["indices_trouves"]:

        if indice == "I01":
            if verite["complice"] != None:
                scores[verite["complice"]] = scores[verite["complice"]] + 15
            elif verite["coupable_principal"] != None:
                scores[verite["coupable_principal"]] = scores[verite["coupable principal"]] + 15

        elif indice == "I02":
            if verite["coupable_principal"] != None:
                scores[verite["coupable_principal"]] = scores[verite["coupable principal"]] + 15

        elif indice == "I05":
            if verite["complice"] != None:
                scores[verite["complice"]] = scores[verite["complice"]] + 15
            elif verite["coupable_principal"] != None:
                scores[verite["coupable principal"]] = scores[verite["coupable principal"]] + 15

        elif indice == "I06":
            if verite["coupable_principal"] != None:
                scores[verite["coupable_principal"]] = scores[verite["coupable principal"]] + 15

            if verite["type_affaire"] == "mise_en_scene":
                if verite["innocente"] != None:
                    scores[verite["innocente"]] = scores[verite["innocente"]] + 15

        elif indice == "I08":
            if verite["type_affaire"] == "mise_en_scene":
                if verite["innocente"] != None:
                    scores[verite["innocente"]] = scores[verite["innocente"]] + 15

    for code in scores:
        if scores[code] > 100:
            scores[code] = 100

        if scores[code] < 0:
            scores[code] = 0



    print()
    print("Scores de suspicion (sur 100) : ")

    with open("data/visiteurs.json", "r", encoding="utf-8") as f:
        visiteurs = json.load(f)

    with open("data/employes.json", "r", encoding="utf-8") as f:
        employes = json.load(f)

    for code in scores:
        for personne in visiteurs:
            if personne["code"] == code:
                print(personne["nom"], ":", scores[code])

        for personne in employes:
            if personne["code"] == code:
                print(personne["nom"], ":", scores[code])

    utils.noter_au_journal("Analyse des indices et recalcul des scores de suspicion.")
    detective["chapitre"] = 5

    entrer()





def _chapitre5(detective, contexte, verite):
    def _chapitre5(detective, contexte, verite):

        print("-" * 70)
        print("CHAPITRE 5 - RECONSTITUTION CHRONOLOGIQUE")
        print("-" * 70)

        print()
        print("Les journaux techniques de la nuit sont enfin exploitables.")
        print("Reconstituez le déroulé des faits pour comprendre la mécanique du vol.")


        resultat = mini_jeux.horaires(detective)

        if resultat == True:

            print()
            print("Bravo ! Vous avez reconstitué correctement la chronologie.")

            if "I07" not in detective["indices_trouves"]:
                detective["indices_trouves"].append("I07")
                print("[+ Indice I07 ajouté à votre dossier]")

            if verite["type_affaire"] == "faux_vol":
                if "I09" not in detective["indices_trouves"]:
                    detective["indices_trouves"].append("I09")
                    print("[+ Indice I09 ajouté à votre dossier]")

        else:
            print()
            print("La chronologie proposée est incorrecte.")
            print("Aucun nouvel indice n'est ajouté.")

        print()
        print("Vous consultez maintenant les cartes d'indices de votre dossier.")

        with open("data/indices.json", "r", encoding="utf-8") as f:
            indices = json.load(f)

        for indice in indices:
            if indice["id"] in detective["indices_trouves"]:
                print()
                print(indice["titre"])
                print(indice["texte"])

        print()
        print("Votre dossier est maintenant complété.")
        print("Vous êtes prêt à passer à l'accusation finale.")

        utils.noter_au_journal("Reconstitution chronologique de la nuit du vol.")
        detective["chapitre"] = 6

        entrer()


def _chapitre6(detective, contexte, verite):

    print("-" * 70)
    print("CHAPITRE 6 - ACCUSATION FINALE")
    print("-" * 70)

    if verite["type_affaire"] == "faux_vol":
        if "I10" not in detective["indices_trouves"]:
            detective["indices_trouves"].append("I10")

    scores = indices.analyser(detective, verite)

    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]

    for indice in detective["indices_trouves"]:

        if indice == "I01":
            if verite["complice"] != None:
                scores[verite["complice"]] = scores[verite["complice"]] + 15
            elif verite["coupable principal"] != None:
                scores[verite["coupable principal"]] = scores[verite["coupable principal"]] + 15

        elif indice == "I02":
            if verite["coupable principal"] != None:
                scores[verite["coupable principal"]] = scores[verite["coupable principal"]] + 15

        elif indice == "I05":
            if verite["complice"] != None:
                scores[verite["complice"]] = scores[verite["complice"]] + 15
            elif verite["coupable principal"] != None:
                scores[verite["coupable principal"]] = scores[verite["coupable principal"]] + 15

        elif indice == "I06":
            if verite["coupable principal"] != None:
                scores[verite["coupable principal"]] = scores[verite["coupable principal"]] + 15

            if verite["type_affaire"] == "mise_en_scene":
                if verite["innocente"] != None:
                    scores[verite["innocente"]] = scores[verite["innocente"]] + 15

        elif indice == "I08":
            if verite["type_affaire"] == "mise_en_scene":
                if verite["innocente"] != None:
                    scores[verite["innocente"]] = scores[verite["innocente"]] + 15

    for code in scores:
        if scores[code] > 100:
            scores[code] = 100

        if scores[code] < 0:
            scores[code] = 0

    with open("data/visiteurs.json", "r", encoding="utf-8") as f:
        visiteurs = json.load(f)

    with open("data/employes.json", "r", encoding="utf-8") as f:
        employes = json.load(f)

    print()
    print("Scores de suspicion (sur 100) : ")

    scores_affiches = {}

    for code in scores:
        scores_affiches[code] = scores[code]

    while len(scores_affiches) > 0:

        maximum = -1
        code_maximum = ""

        for code in scores_affiches:
            if scores_affiches[code] > maximum:
                maximum = scores_affiches[code]
                code_maximum = code

        for personne in visiteurs:
            if personne["code"] == code_maximum:
                print(personne["nom"], maximum)

        for personne in employes:
            if personne["code"] == code_maximum:
                print(personne["nom"], maximum)

        del scores_affiches[code_maximum]

    print()
    print("Le procureur attend votre mandat. Qui est le coupable ?")
    print("Codes : V01 à V07 ou 'aucun'.")

    coupable = ""
    valide = False

    while valide == False:

        coupable = input("Coupable (V01 à V07, ou 'aucun') : ")
        coupable = coupable.strip().upper()

        if coupable == "AUCUN":
            valide = True

        else:
            for visiteur in visiteurs:
                if visiteur["code"] == coupable:
                    valide = True

            if valide == False:
                print("Code inconnu. Veuillez recommencer.")

    complice = "aucun"

    if coupable != "AUCUN":

        print()
        print("Désignez un éventuel complice.")
        print("Codes : E01 à E05 ou 'aucun'.")

        valide = False

        while valide == False:

            complice = input("Complice (E01 à E05, ou 'aucun') : ")
            complice = complice.strip().upper()

            if complice == "AUCUN":
                valide = True

            else:
                for employe in employes:
                    if employe["code"] == complice:
                        valide = True

                if valide == False:
                    print("Code inconnu. Veuillez recommencer.")

    if coupable == "AUCUN":
        coupable = None

    if complice == "AUCUN":
        complice = None

    _conclure(detective, contexte, verite, coupable, complice)


def _conclure(detective, contexte, verite, code_accuse, code_complice):

    print()
    print("-" * 70)
    print("VERDICT")
    print("-" * 70)


    denouement = ""

    if verite["type_affaire"] == "faux_vol":

        if code_accuse == None:
            denouement = "affaire_resolue"
        else:
            denouement = "erreur_judiciaire"

    elif code_accuse == None:
        denouement = "affaire_non_resolue"

    elif code_accuse != verite["coupable principal"]:
        denouement = "erreur_judiciaire"

    elif verite["complice"] != None:

        if code_complice == verite["complice"]:
            denouement = "affaire_resolue"
        else:
            denouement = "coupable_trouve_complice_manquant"

    else:

        if code_complice == None:
            denouement = "affaire_resolue"
        else:
            denouement = "erreur_judiciaire"


    if denouement == "affaire_resolue":
        detective["score"] = detective["score"] + 60

        print()
        print("Bravo ! Vous avez résolu l'affaire.")

    elif denouement == "coupable_trouve_complice_manquant":
        detective["score"] = detective["score"] + 30

        print()
        print("Vous avez trouvé le coupable, mais votre accusation concernant le complice est incorrecte ou incomplète.")

    elif denouement == "erreur_judiciaire":
        detective["score"] = detective["score"] + 10

        print()
        print("Une erreur judiciaire a été commise.")
        print("Vos accusations ne correspondent pas à la vérité.")

    elif denouement == "affaire_non_resolue":
        detective["score"] = detective["score"] + 5

        print()
        print("Faute d'accusation, le parquet classe l'affaire sans suite.")
        print("L'affaire du Louvre restera non résolue.")


    nom_coupable = "Aucun"
    nom_complice = "Aucun"

    with open("data/visiteurs.json", "r", encoding="utf-8") as f:
        visiteurs = json.load(f)

    with open("data/employes.json", "r", encoding="utf-8") as f:
        employes = json.load(f)

    for visiteur in visiteurs:
        if visiteur["code"] == verite["coupable principal"]:
            nom_coupable = visiteur["nom"]

    if verite["complice"] != None:
        for employe in employes:
            if employe["code"] == verite["complice"]:
                nom_complice = employe["nom"]


    print()
    print("Type d'affaire réel :", verite["type_affaire"])
    print("Coupable réel :", nom_coupable)

    if verite["complice"] != None:
        print("Complice réel :", nom_complice)

    print("Score final du détective :", detective["score"])


    accusation_complice = "Aucun"

    if code_complice != None:
        accusation_complice = code_complice

    accusation_coupable = "Aucun"

    if code_accuse != None:
        accusation_coupable = code_accuse


    with open("data/rapport_final.txt", "w", encoding="utf-8") as f:

        f.write("RAPPORT FINAL DE L'ENQUETE\n")
        f.write("--------------------------\n")
        f.write("Detective : " + detective["nom"] + "\n")
        f.write("Type d'affaire : " + verite["type_affaire"] + "\n")
        f.write("Veritable coupable : " + nom_coupable + "\n")
        f.write("Veritable complice : " + nom_complice + "\n")
        f.write("Coupable accuse : " + accusation_coupable + "\n")
        f.write("Complice accuse : " + accusation_complice + "\n")
        f.write("Denouement : " + denouement + "\n")
        f.write("Score final : " + str(detective["score"]) + "\n")

    print()
    print("Rapport final enregistré dans data/rapport_final.txt")



    with open("data/journal_enquete.txt", "a", encoding="utf-8") as f:

        f.write("Fin de l'enquete : " + denouement + "\n")
        f.write("Score final : " + str(detective["score"]) + "\n")

    print()
    print("Journal de bord enregistré dans data/journal_enquete.txt")

    print()
    print("Merci d'avoir enquêté, Détective", detective["nom"], "!")





def debuter_enquete(detective):
    if sauvegarde.verifier():
        reponse = input("Une ancienne partie existe. Voulez-vous la reprendre ? (oui/non) : ")
        reponse = reponse.strip().lower()

        if reponse == "oui":
            detective, contexte, verite = sauvegarde.charger()
            _afficher_etat(detective, verite)

        else:
            contexte = {"interroges": []}
            verite = _generer_partie()

    else:
        contexte = {"interroges": []}
        verite = _generer_partie()

    while detective["chapitre"] <= 5:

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

        sauvegarde.sauvegarder(detective, contexte, verite)

    _chapitre6(detective, contexte, verite)
    sauvegarde.effacer()



