import jeu
import utils
import main
import personnages
import indices
import enquete
import mini_jeux



def tester():
    choix = input("Que veux-tu tester ? ")




    if choix == "jeu":
        fonction = input("Quelle fonction ? ")

        if fonction == "_generer_partie":
            print(jeu._generer_partie())



        elif fonction == "_afficher_etat":
            detective = {"nom": "Test", "chapitre": 1, "score": 20,
                         "suspects_identifies": ["V01"], "indices_trouves": ["I01"]}
            verite = jeu._generer_partie()
            jeu._afficher_etat(detective, verite)



        elif fonction == "_relever_indice":
            detective = {"indices_trouves": []}
            verite = jeu._generer_partie()
            code = input("Code de l'indice : ")
            jeu._relever_indice(detective, code, verite)
            print(detective["indices_trouves"])



        elif fonction == "_chapitre1":
            detective = {"nom": "Test", "chapitre": 1, "score": 0,
                         "suspects_identifies": [], "indices_trouves": []}
            jeu._chapitre1(detective, {}, jeu._generer_partie())
            print(detective["chapitre"])



        elif fonction == "_chapitre2":
            detective = {"nom": "Test", "chapitre": 2, "score": 0,
                         "suspects_identifies": [], "indices_trouves": []}
            jeu._chapitre2(detective, {}, jeu._generer_partie())
            print(detective["chapitre"])



        elif fonction == "_chapitre3":
            detective = {"nom": "Test", "chapitre": 3, "score": 0,
                         "suspects_identifies": [], "indices_trouves": []}
            contexte = {"interroges": []}
            jeu._chapitre3(detective, contexte, jeu._generer_partie())
            print(detective["chapitre"])


        elif fonction == "_chapitre4" :
            detective = {
                "nom": "Test",
                "chapitre": 4,
                "score": 50,
                "suspects_identifies": [],
                "indices_trouves": ["I01", "I03", "I05"]
                }

            contexte = {"interroges": []}

            verite = jeu._generer_partie()

            jeu._chapitre4(detective, contexte, verite)


        elif fonction == "_chapitre5" :
            detective = {
                "nom": "Test",
                "chapitre": 5,
                "score": 50,
                "suspects_identifies": [],
                "indices_trouves": ["I01", "I02", "I03", "I05", "I06"]
                }

            contexte = {"interroges": []}

            verite = jeu._generer_partie()

            jeu._chapitre5(detective, contexte, verite)



        elif fonction == "debuter_enquete":
            detective = {"nom": "Test", "chapitre": 1, "score": 0,
                         "suspects_identifies": [], "indices_trouves": []}
            jeu.debuter_enquete(detective)

        elif fonction == "_chapitre6" :
            detective = {
                "nom": "Test",
                "chapitre": 6,
                "score": 0,
                "suspects_identifies": [],
                "indices_trouves": []
                }

            verite = jeu._generer_partie()
            print("Affaire pour tester :", verite["type_affaire"])

            contexte = {"interroges": []}

            jeu._chapitre6(detective, contexte, verite)

        elif fonction == "_conclure":
            detective = {
                "nom": "Test",
                "chapitre": 6,
                "score": 50,
                "suspects_identifies": [],
                "indices_trouves": []
                }
            verite = jeu._generer_partie()
            contexte = {"interroges": []}

            jeu._conclure(
                detective,
                contexte,
                verite,
                verite["coupable_principal"],
                verite["complice"]
                )



    elif choix == "main":
        main.main()






    elif choix == "utils":
        fonction = input("Quelle fonction ? ")

        if fonction == "chemin":
            print(utils.chemin("visiteurs.json"))



        elif fonction == "charger_fichier":
            print(utils.charger_fichier("visiteurs.json"))






    elif choix == "personnages":
        print(personnages.VISITEURS)
        print(personnages.EMPLOYES)
        print(personnages.CODES)






    elif choix == "indices":
        fonction = input("Quelle fonction ? ")



        if fonction == "choisir_indices":
            type_affaire = input("Type d'affaire : ")
            print(indices.choisir_indices(type_affaire))



        elif fonction == "cartes_trouvees":
            detective = {"indices_trouves": ["I01", "I02"]}
            print(indices.cartes_trouvees(detective, jeu._generer_partie()))



        elif fonction == "analyser":
            detective = {"indices_trouves": ["I01", "I02"]}
            print(indices.analyser(detective, jeu._generer_partie()))
            print(detective["hypotheses"])



        elif fonction == "afficher_scores":
            scores = {"V01": 24, "V02": 80, "E01": 45}
            indices.afficher_scores(scores)



        elif fonction == "afficher_cartes":
            detective = {"indices_trouves": ["I01", "I02"]}
            indices.afficher_cartes(detective, jeu._generer_partie())






    elif choix == "mini_jeux":
        fonction = input("Quelle fonction ? ")

        if fonction == "_charger_enigme":
            print(mini_jeux._charger_enigme(input("Identifiant : ")))



        elif fonction == "_normaliser":
            print(mini_jeux._normaliser(input("Texte : ")))



        elif fonction == "enigme_logique":
            detective = {"score": 0}
            print(mini_jeux.enigme_logique(detective))
            print("Score :", detective["score"])


        elif fonction == "mots_cles":
            detective = {"score": 0}
            print(mini_jeux.mots_cles(detective))
            print("Score :", detective["score"])



        elif fonction == "incoherence":
            detective = {"score": 0}
            print(mini_jeux.incoherence(detective, jeu._generer_partie()))
            print("Score :", detective["score"])



        elif fonction == "horaires":
            detective = {"score": 0}
            print(mini_jeux.horaires(detective))
            print("Score :", detective["score"])





    elif choix == "enquete":
        fonction = input("Quelle fonction ? ")

        if fonction == "trouver_personne":
            print(enquete.trouver_personne(input("Code : ")))



        elif fonction == "interroger":
            detective = {"nom": "Test", "chapitre": 3, "score": 0,
                         "suspects_identifies": [], "indices_trouves": []}
            contexte = {"interroges": []}
            verite = jeu._generer_partie()
            enquete.interroger(detective, input("Code : "), verite, contexte)
            print("Score :", detective["score"])



if __name__ == "__main__":
    tester()
