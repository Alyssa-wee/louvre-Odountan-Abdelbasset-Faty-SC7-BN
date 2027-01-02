# Le Mystère  du Louvre

## 1. Présentation générale

### Description du projet

Le Mystère du Louvre est un jeu d'enquête policière développé en Python, dans lequel le joueur incarne un détective chargé de résoudre l'une des affaires les plus mystérieuses de Paris : le vol de bijoux au musée du Louvre.

Après la disparition de quatre pièces dans la Galerie d'Apollon du musée du Louvre, le détective doit mener son enquête pour découvrir ce qui s'est réellement passé. Pour cela, il peut examiner les lieux, interroger les visiteurs et les employés du musée et résoudre différentes énigmes afin de découvrir la vérité.


### Contributeurs

Ce projet a été réalisé par :

- Alyssa FATY
- Célia ODOUNTAN
- Aryn ABDELBASSET

### Installation

Pour réaliser ce projet, nous avons utilisé Python
et PyCharm.

Pour récupérer le projet sur son ordinateur, il faut avoir installé Python 3, Git et PyCharm.

1. Se rendre sur le dépot GitHib du projet.
2. Cliquer sur  "Code" et copier le lien HTTPS du dépôt.
3. Ouvrir PyCharm et cliquer sur "Get from Version Control".
4. Coller le lien HTTPS dans le chanp "URL".
5. Sélectionner le dossier dans lequel enregistrer le projet puis "Clone".

Vérifier que l'interpréteur Python est bien configuré et que le dosier 'data' est présent.

### Utilisation 

Pour lancer le jeu, il suffit d'ouvrir le ficher 'main.py' dans PyCharm et de cliquer sur le bouton vert "Run".

Une fois le programme lancé, le joueur doit saisisr le nom de son détective. Il peut ensuite commencer son enquête et suivre les différentes étapes proposées.

Si une ancienne partie a été sauvegardée, le joueur peut choisir de la reprendre ou commencer une nouvelle enquête.

Au cours du jeu, le joueur doit saisir ses réponses au clavier et les valider avec la touche Entrée.

Par exemple, lors des interrogatoires, le jouer peut saisir le code 'V01' pour interroger un visiteur, 'AIDE' pour obtenir de l'aide ou 'SUITE' pour poursuivre son enquête. 

### Fonctionnalités principales

Le joueur devra progresser à travers les six chapitres en réalisant différentes actions.

- **Génération aléatoire de l'affaire**

À chaque nouvelle partie, une affaire est générée aléatoirement. Il existe quatre scénarios possibles : un voleur unique, un voleur avec complice, un faux vol ou une mise en scène.

- **Gestion des suspects**

Chaque personnage possède un code permettant de l'identifier. Les visiteurs ont un code commençant par V et les employés un code commençant par E.

- **Interrogatoires**

Le joueur peut interroger les visiteurs et les employés du musée. Leurs témoignages dépendent de leur implication dans l'affaire. Le joueur doit également prêter attention à leurs réactions.

- **Découverte et analyse des indices**

En examinant les lieux, le joueur découvre différents indices. Certains permettent d'innocenter des personnages tandis que d'autres renforcent les soupçons à leur égard. Chaque personnage possède un score de suspicion sur 100.

- **Mini-jeux**

Quatre. Mini jeux sont proposés au cours de l'enquête :

- Retrouver le code d'accès à la salle des caméras.
- Retrouver un mot-clé dans le registre de nuit.
- Repérer une incohérence
- Remettre les évènements de la nuit dans l'ordre chronologique.

Le joueur peut gagner perdre des points selon ses réponses. En cas d'échecs, il peut tout de même poursuivre son enquête.

- **Progression dans les six chapitres**

Le joueur commence par découvrir le contexte de l'affaire.
Il doit ensuite examiner les lieux, rechercher des indices, interroger les personnes présentes et analyser les informations recueillies avant de procéder à l'accusation finale.

- **Sauvegarde et reprise de l'enquête**

La partie est automatiquement sauvegardée à fin de chacun des cinq premiers chapitres. Les joueurs peut ainsi reprendre son enquête sans perdre les informations déjà recueillies.

- **Accusation finale**

À partir des indices et des témoignages recueillis, le joueur doit déterminer ce qui s'est réellement passé.
La conclusion de l'enquête dépend de son accusation et du scénario généré en début de partie.








