# SAÉ Java - Jeu Wordle en Console

**Auteur :** Tiago DOS SANTOS
**Projet :** Réalisation d'un clone du jeu Wordle en Java (Application Console)

---

## 📝 Description du Projet

Ce projet a été réalisé dans le cadre de la SAÉ Java. Il s'agit d'une adaptation du célèbre jeu "Wordle" jouable directement dans le terminal. Le but du jeu est de deviner un mot secret de 5 lettres en un maximum de 6 tentatives.

À chaque tentative, le jeu fournit des indices visuels sur l'état de chaque lettre proposée :
* **OK** : La lettre est correcte et bien placée.
* **PRESENT** : La lettre est présente dans le mot secret, mais mal placée.
* **ABSENT** : La lettre n'existe pas dans le mot secret.

##  Fonctionnalités Principales

* **Chargement dynamique des mots :** Le dictionnaire de mots est chargé au démarrage depuis un fichier JSON (`mots.json`).
* **Validation stricte des saisies :** Le jeu n'accepte que des mots de 5 lettres, composés uniquement de caractères alphabétiques et sans lettres en double.
* **Système d'essais sécurisé :** Une proposition invalide de la part de l'utilisateur déclenche un message d'erreur mais ne consomme pas de tentative.
* **Affichage de la grille :** Un historique clair des mots joués et de l'état des lettres est affiché à chaque tour, ainsi que le nombre d'essais restants.
* **Détection de fin de partie :** Arrêt automatique avec message personnalisé en cas de victoire ou d'épuisement des 6 essais.

##  Structure du Code 

Le projet respecte les principes de la programmation orientée objet à travers 5 composants principaux :

* `Main.java` : Le point d'entrée du programme. Initialise le dictionnaire et lance le moteur de jeu.
* `Game.java` : Le moteur du jeu. Orchestre la boucle principale, gère les interactions avec le joueur (Scanner) et affiche la grille.
* `Word.java` : Représente un mot. Gère la validation des règles métier (taille, format) et l'algorithme d'analyse croisée des lettres (`analyzeAgainst`).
* `LetterStatus.java` : Énumération (`enum`) définissant les 3 états possibles d'une lettre (OK, PRESENT, ABSENT) pour un code robuste.
* `WordRepository.java` : Gestionnaire de données responsable de la lecture du fichier `.json` et de la sélection aléatoire du mot secret.

##  Prérequis et Exécution

### Prérequis
* Java Development Kit (JDK) 17 ou supérieur installé.
* Un éditeur de code comme Visual Studio Code ou IntelliJ IDEA.
* La bibliothèque JSON externe requise par l'énoncé (située dans le dossier `wordset_bundle_etudiant/jar/wordset.jar`).

### Lancement depuis Visual Studio Code
1. Ouvrez le dossier racine du projet `SAE_java` dans VS Code.
2. Assurez-vous que le fichier `wordset.jar` est bien ajouté au **Classpath** (dans l'onglet *Java: Projects > Libraries*).
3. Ouvrez le fichier `Main.java`.
4. Cliquez sur le bouton **Run** situé au-dessus de la méthode `main()`.
5. Le jeu se lancera directement dans l'onglet **Terminal** de l'éditeur.

---

*Projet réalisé avec passion. Bon jeu !*
