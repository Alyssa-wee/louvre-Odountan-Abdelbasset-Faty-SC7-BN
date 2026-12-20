import jeu
import utils
import main



def tester():
    choix = input("Quelle fonction veux-tu tester ? ")

    if choix == "jeu":
        fonction = input("Quelle fonction de jeu veux-tu tester ? ")
        if fonction == "_generer_partie":
            resultat = jeu._generer_partie()
            print(resultat)
        elif fonction == "_afficher_etat":
            detective = {
                "nom": "Test",
                "chapitre": 1,
                "score": 20,
                "suspects_identifies": ["V01"],
                "indices_trouves": ["I01"]
            }

            verite = jeu._generer_partie()

            jeu._afficher_etat(detective, verite)
        elif fonction == "_relever_indice":
            detective = {
                "nom": "Test",
                "chapitre": 1,
                "score": 20,
                "suspects_identifies": [],
                "indices_trouves": []
            }

            verite = jeu._generer_partie()

            code = input("Quel code d'indice veux-tu tester ? ")

            jeu._relever_indice(detective, code, verite)

            print(detective["indices_trouves"])

        elif fonction == "_chapitre1":
            detective = {
                "nom": "Test",
                "chapitre": 1,
                "score": 0,
                "suspects_identifies": [],
                "indices_trouves": []
            }

            contexte = {}
            verite = jeu._generer_partie()

            jeu._chapitre1(detective, contexte, verite)

            print("Chapitre après le test :", detective["chapitre"])

        elif fonction == "_chapitre2":
            detective = {
                "nom": "Test",
                "chapitre": 2,
                "score": 0,
                "suspects_identifies": [],
                "indices_trouves": []
            }

            verite = jeu._generer_partie()
            contexte = {}

            jeu._chapitre2(detective, contexte, verite)

            print("Chapitre après le test :", detective["chapitre"])
            print("Indices trouvés :", detective["indices_trouves"])

        elif fonction == "_chapitre3":
            detective = {
                "nom": "Test",
                "chapitre": 3,
                "score": 0,
                "suspects_identifies": [],
                "indices_trouves": []
            }

            verite = jeu._generer_partie()
            contexte = {
                "interroges": []
            }

            jeu._chapitre3(detective, contexte, verite)

            print("Chapitre après le test :", detective["chapitre"])
            print("Indices trouvés :", detective["indices_trouves"])

        elif fonction == "debuter_enquete":
            detective = {
                "nom": "Test",
                "chapitre": 1,
                "score": 0,
                "suspects_identifies": [],
                "indices_trouves": []
            }

            jeu.debuter_enquete(detective)


    elif choix == "main":
        main.main()

    elif choix == "utils":
        fonction = input("Quelle fonction de jeu veux-tu tester ? ")
        if fonction == "chemin":
            print(utils.chemin("visiteurs.json"))
        if fonction == "charger_fichier":
            print(utils.charger_fichier("visiteurs.json"))

if __name__ == "__main__":
    tester()