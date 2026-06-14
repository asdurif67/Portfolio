import math
import json

# ON reprend ce code de la 1ère SAE  (pour l'évaluation des erreurs)

def nb_erreurs(d1, d2):
    """
    Compte le nombre de différences entre deux dictionnaires d'affectation.
    """
    erreurs = 0
    eleves = list(d1)
    i = 0
    while i < len(eleves):
        eleve = eleves[i]
        if eleve in d2 and d1[eleve] != d2[eleve]:
            erreurs += 1
        i += 1
    return erreurs

# ----------------------------------------------------------------------------------------------------------------------------------------------- #
# SAÉ 2

# Q1 :

def create_answers_from_text_file(nom_fichier):
    
    #Lit un fichier de réponses et retourne un dictionnaire.
    #La clé est le nom de l'élève
    #Valeur : Liste de 10 entiers (les réponses)

    reponses = {}
    with open(nom_fichier, 'r', encoding='utf-8') as f:
        lignes = f.readlines()
        
    i = 0
    while i < len(lignes):
        ligne = lignes[i].strip()
        if ligne: # Vérifie que la ligne n'est pas vide
            parties = ligne.split(":")
            nom = parties[0]
            scores_str = parties[1].split("/")
            
            scores_int = []
            j = 0
            while j < len(scores_str):
                scores_int.append(int(scores_str[j]))
                j += 1
            
            reponses[nom] = scores_int
        i += 1
    return reponses

#Q2 :

def Euclidean_distance(rep1, rep2):
    
    #Calcule la distance Euclidienne entre deux listes de réponses (entiers).
    
    somme_carres = 0
    i = 0
    while i < len(rep1):
        diff = rep1[i] - rep2[i]
        somme_carres += (diff * diff)
        i += 1
    return math.sqrt(somme_carres)

#Q3 :

def Euclidean_house(answer, references):
    
    #Trouve la maison du plus proche voisin (1-NN)
    
    min_dist = float('inf')
    best_house = None
    
    i = 0
    while i < len(references):
        ref = references[i]
        dist = Euclidean_distance(answer, ref['answer'])
        if dist < min_dist:
            min_dist = dist
            best_house = ref['house']
        i += 1
        
    return best_house

#Q4 :

def Euclidean_repartition(reponses, references):
    
    #Crée un dictionnaire d'affectation {Nom: Maison} basé sur le voisin le + proche
    
    affectation = {}
    eleves = list(reponses.keys())
    
    i = 0
    while i < len(eleves):
        nom = eleves[i]
        answer = reponses[nom]
        maison = Euclidean_house(answer, references)
        affectation[nom] = maison
        i += 1
        
    return affectation

#Q6 : 
def insertion_position_NN(answer, ref, neighbors):
    
    #Trouve l'indice où insérer 'ref' dans 'neighbors' pour garder la liste triée 
    #par distance croissante par rapport à 'answer'.
    
    dist_ref = Euclidean_distance(answer, ref['answer'])
    
    i = 0
    while i < len(neighbors):
        dist_voisin = Euclidean_distance(answer, neighbors[i]['answer'])
        if dist_ref < dist_voisin:
            return i
        i += 1
    
    return len(neighbors)

# Q7 :

def insertion_NN(answer, ref, neighbors, k):
    
    #Insère 'ref' dans 'neighbors' si elle fait partie des k plus proches.
    #Modifie la liste 'neighbors' en place.
    
    position = insertion_position_NN(answer, ref, neighbors)
    
    # Si la position est dans les k premiers, on insère
    if position < k:
        neighbors.insert(position, ref)
        # Si la liste dépasse la taille k, on retire le dernier élément
        if len(neighbors) > k:
            neighbors.pop()

# Q8 :

def NN(answer, references, k):
    
    #Retourne la liste des k plus proches voisins triée par distance.
    
    neighbors = []
    i = 0
    while i < len(references):
        insertion_NN(answer, references[i], neighbors, k)
        i += 1
    return neighbors

# Q9 :

def NN_house(neighbors):
    
    #Détermine la maison majoritaire parmi les voisins .
    #En cas d'égalité ellefavorise la maison du voisin le plus proche.
    
    compteur = {}
    
    # Comptage des maisons
    i = 0
    while i < len(neighbors):
        maison = neighbors[i]['house']
        if maison in compteur:
            compteur[maison] += 1
        else:
            compteur[maison] = 1
        i += 1
    
    # Trouver le nombre max de votes
    max_votes = 0
    list_votes = list(compteur.values())
    j = 0
    while j < len(list_votes):
        if list_votes[j] > max_votes:
            max_votes = list_votes[j]
        j += 1
            
    # Identifier les maisons candidates (celles qui ont le max de votes)
    candidates = []
    list_maisons = list(compteur.keys())
    m = 0
    while m < len(list_maisons):
        if compteur[list_maisons[m]] == max_votes:
            candidates.append(list_maisons[m])
        m += 1
    
    # Si une seule maison gagne
    if len(candidates) == 1:
        return candidates[0]
    
    # En cas d'égalité, on regarde les voisins du plus proche au plus éloigné
    # La première maison rencontrée qui fait partie des candidates gagne
    n = 0
    while n < len(neighbors):
        maison_voisin = neighbors[n]['house']
        # On vérifie si cette maison est dans les candidates (implémentation manuelle du "in")
        c = 0
        est_candidat = False
        while c < len(candidates):
            if candidates[c] == maison_voisin:
                est_candidat = True
            c += 1
        
        if est_candidat:
            return maison_voisin
        n += 1
        
    return None # Ne devrait pas arriver

# Q10 :

def NN_repartition(reponses, references, k):
    
    affectation = {}
    eleves = list(reponses.keys())
    
    i = 0
    while i < len(eleves):
        nom = eleves[i]
        answer = reponses[nom]
        voisins = NN(answer, references, k)
        maison = NN_house(voisins)
        affectation[nom] = maison
        i += 1
        
    return affectation

