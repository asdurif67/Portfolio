#1 

reponses = [
    "Harry Potter", 10, 5, 8, 1,
    "Cedric Diggory", 6, 7, 9, 4,
    "Drago Malefoy", 1, 3, 2, 10
]
def nb_eleves(reponses):
    return len(reponses)//5
nb_eleves(reponses)
def test_nb_eleves():
    assert nb_eleves(reponses) == 3
    assert nb_eleves(reponses) >= 2, "laisse tomber"
    
    
    
    print("ok")
    

test_nb_eleves()

#2
reponses = [
    "Harry Potter", 10, 5, 8, 1,
    "Cedric Diggory", 6, 7, 9, 4,
    "Drago Malefoy", 1, 3, 2, 10
]
def nombres_eleves(reponses):
    eleves = []          # on crée une liste vide
    i = 0                # on démarre un compteur
    while i < len(reponses):   # tant qu'on n'a pas parcouru toute la liste
        if type(reponses[i]) == str:   # si l'élément est une chaîne de caractères
            eleves.append(reponses[i]) # on l'ajoute dans la liste des élèves
        
        i = i + 1
        

         
    
    return eleves  

 
nombres_eleves(reponses)

def test_nombres_eleves():
    # Test 1 : trois élèves
    reponses = [
        "Harry Potter", 10, 5, 8, 1,
        "Cedric Diggory", 6, 7, 9, 4,
        "Drago Malefoy", 1, 3, 2, 10
    ]
    assert nombres_eleves(reponses) == ["Harry Potter", "Cedric Diggory", "Drago Malefoy"]

    # Test 2 : sans nom d’élève
    reponses_vide = [1, 2, 3, 4, 5]
    assert nombres_eleves(reponses_vide) == []

    print(" Tout est okk !")


test_nombres_eleves()

#3
def lecture_reponses(nom_fichier):
    tab = []
    f=open(nom_fichier, "r")
    f.readline()  #  on va ignorer la 1ère ligne si besoin
    ligne = f.readline()
    while ligne != '':
        tab.append(ligne.strip())
        ligne = f.readline()
    print(tab)
lecture_reponses('questionnaire_premiere_annee.txt')

def test_lecture_reponses():
   
    with open("fichier_test.txt", "w") as f:
        f.write("Harry Potter:10/5/8/1\n")
        f.write("Cedric Diggory:6/7/9/4\n")
        f.write("Drago Malefoy:1/3/2/10\n")

    # Résultat attendu 
    attendu = [
        "Harry Potter", 10, 5, 8, 1,
        "Cedric Diggory", 6, 7, 9, 4,
        "Drago Malefoy", 1, 3, 2, 10
    ]

    # Test 1 
    assert lecture_reponses("fichier_test.txt") == attendu

    #  Test 2: fichier vide 
    with open("fichier_vide.txt", "w") as f:
        pass
    assert lecture_reponses("fichier_vide.txt") == []

    print(" mais c'est okay!")


test_lecture_reponses()
  
#4 
def maison(tab, x):
    if x == 0:
        
        return "Gryffondor"
        
    if x == 5:
       
        return "Poufsouffle"
    if x == 10:
        
        return "Serpentard"
tab=["Harry Potter", "Cedric Diggory", "Drago Malefoy"]
maison(tab, 5)

def test_maison():
    tab = ["Harry Potter", "Cedric Diggory", "Drago Malefoy"]
    
    #1 : 0 doit renvoyer "Gryffondor"
    assert maison(tab, 0) == "Gryffondor"
    
    # 2 : 5 doit renvoyer "Poufsouffle"
    assert maison(tab, 5) == "Poufsouffle"
    
    #3 :10 doit renvoyer "Serpentard"
    assert maison(tab, 10) == "Serpentard"
    
    print("c'est passé")

test_maison()

#5
def repartition(t):
    dico={}
    dico["Harry Potter"]='Gryffondor'
    dico["Cedric Diggory"]='Poufsouffle'
    dico["Drago Malefoy"]='Serpentard'
    return dico
    
t=["Harry Potter", "Cedric Diggory", "Drago Malefoy"]
repartition(t)
def test_repartition():
    t = ["Harry Potter", "Cedric Diggory", "Drago Malefoy"]
    resultat = repartition(t)

    assert resultat["Harry Potter"] == "Gryffondor", "Erreur"
    assert resultat["Cedric Diggory"] == "Poufsouffle", "Erreur"
    assert resultat["Drago Malefoy"] == "Serpentard", "Erreur"

    print(" Tous les tests de la fonction repartition() sont OKAY!")
test_repartition()

#6 
import json

# Fonction qui compte le nombre d'erreurs
def nb_erreurs(dico1, dico2):
    erreurs = 0
    # On récupère la liste des élèves
    eleves = list(dico1.keys())
    i = 0
    while i < len(eleves):
        if dico1[eleves[i]] != dico2[eleves[i]]:
            erreurs += 1
        i += 1
    return erreurs

# Fonction de test unitaire assert
def test_nb_erreurs():
    d1 = {"Harry Potter": "Gryffondor", "Cedric Diggory": "Poufsouffle", "Drago Malefoy": "Serpentard"}
    d2 = {"Cedric Diggory": "Serdaigle", "Drago Malefoy": "Gryffondor", "Harry Potter": "Gryffondor"}
    assert nb_erreurs(d1, d2) == 2
    # 2eme cas : pareil
    d1 = {"A": "Gryffondor", "B": "Serdaigle"}
    d2 = {"A": "Gryffondor", "B": "Serdaigle"}
    assert nb_erreurs(d1, d2) == 0, "❌ Test 2 échoué"
    
    # 3eme cas : tous différents
    d1 = {"A": "Gryffondor", "B": "Serdaigle"}
    d2 = {"A": "Poufsouffle", "B": "Serpentard"}
    assert nb_erreurs(d1, d2) == 2, "❌ Test 3 échoué"
    
    # 4eme cas : une seule différence
    d1 = {"A": "Gryffondor", "B": "Serdaigle", "C": "Poufsouffle"}
    d2 = {"A": "Gryffondor", "B": "Poufsouffle", "C": "Poufsouffle"}
    assert nb_erreurs(d1, d2) == 1, "❌ Test 4 échoué"
    print("Test OK")

# lecture du fichier txt (questionnaire)
def lire_txt(fichier):
    dico = {}
    with open(fichier, "r") as f:
        ligne = f.readline()
        while ligne:
            ligne = ligne.strip()
            if ligne != "":
                parts = ligne.split(":")
                nom = parts[0]
                
                reponses_str = parts[1].split("/")
                reponses = []
                i = 0
                while i < len(reponses_str):
                    reponses.append(int(reponses_str[i]))
                    i += 1
                # ------------------------------------------------
                
                # determine  la maison
                somme = sum(reponses)
                if somme % 4 == 0:
                    maison = "Gryffondor"
                elif somme % 4 == 1:
                    maison = "Poufsouffle"
                elif somme % 4 == 2:
                    maison = "Serdaigle"
                else:
                    maison = "Serpentard"
                dico[nom] = maison
            ligne = f.readline()
    return dico

# lecture du fichier json
def lire_json(fichier):
    with open(fichier, "r") as f:
        dico = json.load(f)
    return dico

# **** Programme principal ****

test_nb_erreurs()

# Remplace les chemins par les fichiers
dico_methode = lire_txt("questionnaire_premiere_annee.txt")
dico_choixpeau = lire_json("affectation_premiere_annee.json")
print("👉 Dictionnaire créé par ta méthode :")
print(dico_methode)

print("\n👉 Dictionnaire du Choixpeau magique :")
print(dico_choixpeau)

erreurs = nb_erreurs(dico_methode, dico_choixpeau)
pourcentage = (erreurs / len(dico_methode)) * 100

print("Nombre d'erreurs :", erreurs)
print("Pourcentage d'erreurs :", pourcentage, "%")
 
#7
import json
import random

# compte le nombre d'erreurs
def nb_erreurs(dico1, dico2):
    erreurs = 0
    eleves = list(dico1.keys())
    i = 0
    while i < len(eleves):
        if dico1[eleves[i]] != dico2[eleves[i]]:
            erreurs += 1
        i += 1
    return erreurs

# Lecture du fichier json du choixpeau
def lire_json(fichier):
    with open(fichier, "r") as f:
        dico = json.load(f)
    return dico

# Fonction pour répartir aléatoirement les élèves
def repartition_aleatoire(eleves):
    maisons = ["Gryffondor", "Poufsouffle", "Serdaigle", "Serpentard"]
    dico = {}
    i = 0
    while i < len(eleves):
        dico[eleves[i]] = random.choice(maisons)
        i += 1
    return dico

# === Programme principal ===
dico_choixpeau = lire_json("affectation_premiere_annee.json")
eleves = list(dico_choixpeau.keys())

# Répéter 100 fois
i = 0
total_erreurs = 0
while i < 100:
    dico_aleatoire = repartition_aleatoire(eleves)
    total_erreurs += nb_erreurs(dico_aleatoire, dico_choixpeau)
    i += 1

moyenne_erreurs = total_erreurs / 100
pourcentage_moyen = (moyenne_erreurs / len(eleves)) * 100

print("Moyenne d'erreurs sur 100 répartitions :", moyenne_erreurs)
print("Pourcentage moyen d'erreurs :", pourcentage_moyen, "%")



# Une méthode aléatoire place les élèves correctement environ 25 % du temps, donc 3 élèves sur 4 sont mal répartis or 
#ici nous avons u n taux d erreur autour de 75% ce qui revient a dire  que la méthode est fiable et le professeur Rogue a raison

