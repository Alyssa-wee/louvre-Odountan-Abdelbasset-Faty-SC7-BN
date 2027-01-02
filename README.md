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

Le joueur peut interroger les visiteurs et les employés du musée. Leurs témoignages dépendent de leur implication dans l'affaire. Le joueur doit aussi prêter attention à leurs réactions.

- **Découverte et analyse des indices**

En examinant les lieux, le joueur découvre différents indices. Certains permettent d'innocenter des personnages tandis que d'autres renforcent les soupçons à leur égard. 
Chaque personnage possède un score de suspicion sur 100.

- **Mini-jeux**

Quatre Mini jeux sont proposés au cours de l'enquête :

- Retrouver le code d'accès à la salle des caméras.
- Retrouver un mot-clé dans le registre de nuit.
- Repérer une incohérence.
- Remettre les évènements de la nuit dans l'ordre chronologique.

Le joueur peut gagner perdre des points selon ses réponses. En cas d'échecs, il peut tout de même poursuivre son enquête.

- **Progression dans les six chapitres**

Le joueur commence par découvrir le contexte de l'affaire.
Il doit ensuite examiner les lieux, rechercher des indices, interroger les personnes présentes et analyser les informations recueillies avant de procéder à l'accusation finale.

- **Sauvegarde et reprise de l'enquête**

La partie est automatiquement sauvegardée à fin de chacun des cinq premiers chapitres. Le joueur peut ainsi reprendre son enquête sans perdre les informations déjà recueillies.

- **Accusation finale**

À partir des indices et des témoignages recueillis, le joueur doit déterminer ce qui s'est réellement passé.
La conclusion de l'enquête dépend de son accusation et du scénario généré en début de partie.


## 2. Journal de bord 

### Chronologie du projet

Nous avons commencé notre projet le 1er décembre 2026.
Lors de la première séance, nous avons pris connaissance du sujet et nous nous sommes répartis les premiers modules.

Célia a commencé par le module 'utils.py', Aryn par 'personnages.py' et Alyssa par 'main.py'. Nous avons choisi de ne pas répartir tous les modules dès le début. Lorsqu'une d'entre nous terminait son module, elle choisissait le suivant parmi ceux qui restaientt à réaliser.

Pendant les séances, nous travaillions principalement chacune de notre côté, mais nous nous posions souvent des questions et nous nous entraidions en cas de difficulté.
En dehors des cours, nous communiquions également sur Instagram pour nous tenir au courant de notre avancement.

Au début du projet, nous avons rencontré plusieurs difficultés avec l'utilisation de Git dans PyCharm. Des messages d'erreur apparaissait souvent lorsque nous effectuions des commits, des push ou des pull. Nous avons dû faire appel à plusieurs reprises à nos professeurs pour nous aider à résoudre ces problèmes. Nous avons également dû recommencer une partie de notre travail qui n'avait pas été enregistrée.

Avant le dépôt intermédiaire, nous avions terminé
les trois premiers chapitres de l'enquête, comprenant notamment la découverte du vol, la recherche d'indice et les interrogatoires des personnages.

Nous avons poursuivi le développement du projet pendant les vacances de Noël afin de terminer les derniers chapitre et les mini-jeux restants. À ce stade, nous étions plus à l'aise avec les outils utilisés et nous rencontrions moins de difficultés pour avancer sur nos modules.


### Répartion des tâches

Nous nous sommes répartis les différents modules du projet, afin de pouvoir avancer chacune de notre coté.

| Module ou fichier | Membres | Travail réalisé |
|---|---|---|
| `utils.py` | Célia | Fonctions utilitaires et gestion des fichiers |
| `personnages.py` | Aryn | Chargement des personnages |
| `main.py` | Alyssa | Lancement du jeu et création du détective |
| `sauvegarde.py` | Célia | Sauvegarde, chargement et suppression des parties |
| `indices.py` | Alyssa | Gestion des indices et calcul des scores de suspicion |
| `enquete.py` | Aryn | Gestion des interrogatoires et des témoignages |
| `mini_jeux.py` | Célia | Développement des quatre mini-jeux |
| `jeu.py` | Alyssa | Déroulement des six chapitres de l'enquête |
| `Test-AAC.py` | Alyssa | Mise en place des tests des différentes fonctions |
| `README.md` | Célia | Rédaction et mise en forme du README |

## 3. Contrôle, tests et validation

### Gestion des entrées et des erreurs

Au cours du développement, nous avons pris en compte différentes erreurs que le joueur pouvait commettre lors de sa partie.

- Lors de la création du détective, le joueur ne peut pas saisir un vide ou composé uniquement d'espaces.

- Lors des interrogatoires, si le joueur saisit un code qui ne correspond à aucun personnage un message d'erreur s'affiche.

- Pour certains mini-jeux, nous avons pris en compte des différences entre les majuscules et les minuscules, les espaces et les accents afin de ne pas pénaliser le joueur pour une différence d'écriture.

- Dans le mini-jeu de détection d'incohérences, seules les réponses A, B, ou C sont acceptées. Si le joueur saisit une autre lettre, une nouvelle réponse lui ai demandée sans lui faire perdre de tentative.

- Les scores de suspicion des personnages sont compris entre 0 et 100.

- En cas d'échec à un mini-jeu, le joueur perd des points mais poursuivre son enquête.

- Avant de proposer la reprise d'une partie, le programme vérifie qu'une sauvegarde exploitable existe.

### Bugs connus

Lors de nos tests, nous avons constaté que les scores de suspicion étaient affichés dans l'ordre des personnages et non du plus suspect au moins suspect.

Nous avions déjà créé une fonction permettant de les classer mais nous avions oublié de l'appeler dans le chapitre 4. Nous avons corrigé ce problème puis relancer la partie pour vérifier le résultat.

Après cette correction, nous avons pu terminer une enquête de type voleur unique sans rencontrer de problème bloquant.

### Stratégies de test

Nous avons créé un fichier 'Test-AAC.py' afin de pouvoir tester certaines ponctions, indépendamment du reste du jeu.

Nous avons aussi lancé une partie depuis 'main.py' pour vérifier le fonctionnement des différents modules, lorsqu'ils sont utilisés ensemble.

Pendant cette partie, nous avons volontairement saisi des réponses incorrectes pour observer la réaction du programme. Nous avons aussi interrompu l'enquête au chapitre 4 afin de vérifier que nous pouvions la reprendre sans perdre notre progression.

### Résultats obtenus

| Test effectué | Résultat obtenu |
|---|---|
| Saisie d'un nom vide | Un message d'erreur apparaît et le nom est redemandé. |
| Lancement de l'enquête | Les quatre bijoux et leur valeur totale de 20 600 000 € sont affichés. |
| Saisie des codes 123 puis 154 | Le premier code est refusé et le second permet d'ouvrir la porte. |
| Interrogatoire avec le code V99 | Le programme indique que le code est inconnu. |
| Interrogatoire avec le code v02 | Fantômas est correctement identifié malgré la minuscule. |
| Recherche du mot-clé RESERVES | La réponse est acceptée malgré les majuscules et l'absence d'accents. |
| Reprise de la partie | Le chapitre 4, les 33 points, les deux suspects et les quatre indices sont retrouvés. |
| Détection d'incohérences | La saisie Z est refusée et la réponse b est acceptée. |
| Classement des suspects | Les personnages sont affichés par ordre décroissant de suspicion au chapitre 6. |
| Reconstruction des horaires | La réponse A B C D E F est acceptée après une première erreur. |
| Accusation finale | Carmen Sandiego est reconnue coupable et l'affaire est résolue avec 110 points. |
| Vérification des fichiers | Le rapport et le journal sont mis à jour et la sauvegarde est réinitialisée. |


#### Captures d'écran

**Lancement du jeu et vérification du nom du détective**

![Lancement](captures/test_lancement.png)

**Interrogatoire des personnages**

![Interrogatoires](captures/test_interrogatoires.png)

**Recherche du mot-clé dans le registre**

![Mot-clé](captures/test_mots_cles.png)

**Reprise d'une enquête sauvegardée**

![Sauvegarde](captures/test_sauvegarde.png)

**Reconstitution chronologique**

![Horaires](captures/test_horaires.png)

**Accusation et verdict final**

![Verdict](captures/test_accusations_final.png)

