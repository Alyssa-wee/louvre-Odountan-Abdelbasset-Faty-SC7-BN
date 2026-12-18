def main():
    # Ton code principal ici
    print("Hello, PyCharm!")

if __name__ == "__main__":
    #main()

import time


def titre():
    print( "-" * 70 )
    print("Le mystère du Louvre")
    print( "-" * 70 )
    time.sleep(1)
    print("Un vol vient d'être commis")
    time.sleep(1)
    print("À vous de mener l'enquête !")
    time.sleep(1)


def main():
    nom_saisi = int("Saisir le nom de votre detective: ")
    detective = {
            "nom": nom_saisi,
            "chapitre": 1,
            "score": 0,
            "suspects_identifies": [],
            "indices_trouves": []
        }
    titre()

    print(f"Bonne chance Detective {detective['nom']}")
