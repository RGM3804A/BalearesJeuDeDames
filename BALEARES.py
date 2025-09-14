# -*- coding: utf-8 -*- ## Pour s’assurer de la compatiblite entre correcteurs
import random
random.seed()
 #### REPRESENTATION DES DONNEES
 ###initialisation des grilles et autres variables de jeu

grille_debut_de_partie=[[' ','1','2','3','4','5','6','7'],
                        ['A','n','n','n','n','n','n','n'],
                        ['B','n','n','n','n','n','n','n'],
                        ['C',' ',' ',' ',' ',' ',' ',' '],# grilles qui servent pour les tests et les initialisations
                        ['D',' ',' ',' ',' ',' ',' ',' '],
                        ['E',' ',' ',' ',' ',' ',' ',' '],
                        ['F','b','b','b','b','b','b','b'],
                        ['G','b','b','b','b','b','b','b']]
grille_milieu_de_partie=[[' ','1','2','3','4','5','6','7'],
                         ['A','n','n','n','b','n','n',' '],
                         ['B','b','n',' ',' ','b','n','n'],
                         ['C',' ',' ',' ',' ',' ',' ','n'],
                         ['D',' ',' ',' ',' ',' ','b','n'],
                         ['E',' ',' ',' ',' ',' ',' ','n'],
                         ['F',' ','n','n',' ',' ',' ',' '],
                         ['G','b','b',' ','b',' ',' ','b']]
grille_fin_de_partie=[[' ','1','2','3','4','5','6','7'],
                      ['A',' ','b','b',' ','n','n',' '],
                      ['B',' ','b',' ',' ',' ',' ',' '],
                      ['C',' ','n',' ',' ',' ',' ','b'],
                      ['D','n','n',' ',' ',' ',' ','n'],
                      ['E','b',' ','n',' ',' ',' ',' '],
                      ['F',' ',' ','n',' ',' ',' ',' '],
                      ['G',' ',' ',' ',' ',' ',' ',' ']]
grille_fin_de_partie1=[[' ','1','2','3','4','5','6','7'],
                       ['A',' ','b','b',' ','n','n',' '],
                       ['B',' ','b',' ',' ',' ',' ',' '],
                       ['C',' ','b',' ',' ',' ',' ','b'],
                       ['D','b','b',' ',' ',' ',' ','n'],
                       ['E',' ',' ','b',' ',' ',' ',' '],
                       ['F',' ',' ','b',' ',' ',' ',' '],
                       ['G',' ','b',' ',' ',' ',' ',' ']]
grille_fin_de_partie2=[[' ','1','2','3','4','5','6','7'],
                       ['A',' ','n','n',' ','b','b',' '],
                       ['B',' ','n',' ',' ',' ',' ',' '],
                       ['C',' ','n',' ',' ',' ',' ','n'],
                       ['D','n','n',' ',' ',' ',' ','b'],
                       ['E',' ',' ','n',' ',' ',' ',' '],
                       ['F',' ',' ','n',' ',' ',' ',' '],
                       ['G',' ','n',' ',' ',' ',' ',' ']]
#grille_fin_de_partie3=[[' ','1','2','3','4','5','6','7'],
#                       ['A',' ',' ',' ',' ',' ',' ',' '],
#                       ['B',' ','b',' ','n',' ',' ',' '],
#                       ['C',' ','b',' ','n',' ',' ',' '],
#                       ['D',' ','b',' ','n',' ',' ',' '],cas impossible
#                       ['E',' ',' ',' ',' ',' ',' ',' '],
#                       ['F',' ',' ',' ',' ',' ',' ',' '],
#                       ['G',' ',' ',' ',' ',' ',' ',' ']]


nb_de_pion_blanc,nb_de_pion_noir=14,14 #Ces deux variables représentent le nombre de pions des joueurs
#pion_noir_pris,pion_blanc_pris=0,0 #Ces deux variables représentent les pions capturés par les 2 joueurs
#tour_blanc,tour_noir=True,False #Le joueur qui va commencer est le joueur 1 avec les pions blancs

joueur_blanc=['b',nb_de_pion_blanc]  #liste avec les données (char [symbole du pion], int [nombre de pion du joueur]...
joueur_noir=['n',nb_de_pion_noir]    # ... booleen [tour ou non du joueur])

 #### REPRESENTATION GRAPHIQUE
def afficher_grille(grille) :#affichages de la grille
    nb_de_pion_blanc, nb_de_pion_noir=0,0
    for ligne in grille:#parcours des lignes
        print("")#saut de ligne
        for colonne in ligne :#parcours des colonnes
            print(colonne,"| ",end="")#affichage de la case
            if colonne=='b':#décompte des pions blanc
                nb_de_pion_blanc+=1
            if colonne=='n':#décompte des pions noir
                nb_de_pion_noir+=1
    print("")  # saut de ligne pour la lisibilité de la console
    print("Nombre de pion blanc :", nb_de_pion_blanc, "Nombre de pion noir :",nb_de_pion_noir) #décompte du nombres de pions
    return nb_de_pion_blanc, nb_de_pion_noir

#### SAISIE
###fonctions de verification
#jeux de tests
def test_est_dans_grille():# teste la fonction est_dans_grille
    assert est_dans_grille("A", "8", ["A","B","C","D","E","F","G"], 7)==False , "test" # 1 chiffre qui n'est pas dans le tableau
    assert est_dans_grille("D", "0", ["A","B","C","D","E","F","G"], 7)==False , "test" # lettres et chiffres inversé
    assert est_dans_grille("L", "2", ["A","B","C","D","E","F","G"], 7)==False , "test" # 1 lettres qui n'est pas dans le tableau
    assert est_dans_grille("5", "2", ["A","B","C","D","E","F","G"], 7)==False , "test" # 2 chiffres
    assert est_dans_grille("A", "H", ["A","B","C","D","E","F","G"], 7)==False , "test" # 2 lettres
    assert est_dans_grille("A", "7", ["A","B","C","D","E","F","G"], 7)==True , "test"
    assert est_dans_grille("G", "1", ["A","B","C","D","E","F","G"], 7)==True , "test"

def test_est_au_bon_format():# teste la fonction est_au_bon_format
    assert (est_au_bon_format("F5")==True)
    assert (est_au_bon_format("A7")==True)
    assert (est_au_bon_format("AF6")==False) # 2 lettres, 1 chiffre
    assert (est_au_bon_format("A16")==False) # 1 lettre, 2 chiffres
    assert (est_au_bon_format("G8")==False) # 1 chiffre trop grand
    assert (est_au_bon_format("H1")==False) # 1 lettre absente du tableau
    assert (est_au_bon_format("1A")==False) # lettres et chiffres inversée
    assert (est_au_bon_format("A0")==False) # le 0 qui n'est pas dans le tableau

def test_deplacement_eliminations():# teste la fonction deplacement par éliminations     attention même en test la fonction prend la vrai variable puis la modifie au fur et à mesure des assert
    assert deplacement_eliminations(grille_debut_de_partie, joueur_noir, (2,4), (6,4)) == ([[' ','1','2','3','4','5','6','7'],
                                                                                            ['A','n','n','n','n','n','n','n'],
                                                                                            ['B','n','n','n',' ','n','n','n'],
                                                                                            ['C',' ',' ',' ',' ',' ',' ',' '],
                                                                                            ['D',' ',' ',' ',' ',' ',' ',' '],
                                                                                            ['E',' ',' ',' ',' ',' ',' ',' '],
                                                                                            ['F','b','b','b','n','b','b','b'],
                                                                                            ['G','b','b','b','b','b','b','b']],True),"B4 à F4"
    assert deplacement_eliminations(grille_debut_de_partie, joueur_noir, (1,4), (1,5)) == ([[' ','1','2','3','4','5','6','7'],
                                                                                            ['A','n','n','n','n','n','n','n'],
                                                                                            ['B','n','n','n',' ','n','n','n'],
                                                                                            ['C',' ',' ',' ',' ',' ',' ',' '],
                                                                                            ['D',' ',' ',' ',' ',' ',' ',' '],
                                                                                            ['E',' ',' ',' ',' ',' ',' ',' '],
                                                                                            ['F','b','b','b','n','b','b','b'],
                                                                                            ['G','b','b','b','b','b','b','b']],False), "A4 à A5"
    assert deplacement_eliminations(grille_milieu_de_partie, joueur_blanc, (7,7), (5,7)) ==([[' ','1','2','3','4','5','6','7'],
                                                                                             ['A','n','n','n','b','n','n',' '],
                                                                                             ['B','b','n',' ',' ','b','n','n'],
                                                                                             ['C',' ',' ',' ',' ',' ',' ','n'],
                                                                                             ['D',' ',' ',' ',' ',' ','b','n'],
                                                                                             ['E',' ',' ',' ',' ',' ',' ','b'],
                                                                                             ['F',' ','n','n',' ',' ',' ',' '],
                                                                                             ['G','b','b',' ','b',' ',' ',' ']],True), "G7 à E5"
    assert deplacement_eliminations(grille_milieu_de_partie, joueur_blanc, (7,1), (6,2)) == ([[' ','1','2','3','4','5','6','7'],
                                                                                              ['A','n','n','n','b','n','n',' '],
                                                                                              ['B','b','n',' ',' ','b','n','n'],
                                                                                              ['C',' ',' ',' ',' ',' ',' ','n'],
                                                                                              ['D',' ',' ',' ',' ',' ','b','n'],
                                                                                              ['E',' ',' ',' ',' ',' ',' ','b'],
                                                                                              ['F',' ','n','n',' ',' ',' ',' '],
                                                                                              ['G','b','b',' ','b',' ',' ',' ']],False), "G1 à F2"
    assert deplacement_eliminations(grille_milieu_de_partie, joueur_noir, (2,6), (4,6)) == ([[' ','1','2','3','4','5','6','7'],
                                                                                             ['A','n','n','n','b','n','n',' '],
                                                                                             ['B','b','n',' ',' ','b',' ','n'],
                                                                                             ['C',' ',' ',' ',' ',' ',' ','n'],
                                                                                             ['D',' ',' ',' ',' ',' ','n','n'],
                                                                                             ['E',' ',' ',' ',' ',' ',' ','b'],
                                                                                             ['F',' ','n','n',' ',' ',' ',' '],
                                                                                             ['G','b','b',' ','b',' ',' ',' ']],True), "B6 à D6"
    assert deplacement_eliminations(grille_milieu_de_partie, joueur_noir, (1,2), (2,1)) == ([[' ','1','2','3','4','5','6','7'],
                                                                                             ['A','n','n','n','b','n','n',' '],
                                                                                             ['B','b','n',' ',' ','b',' ','n'],
                                                                                             ['C',' ',' ',' ',' ',' ',' ','n'],
                                                                                             ['D',' ',' ',' ',' ',' ','n','n'],
                                                                                             ['E',' ',' ',' ',' ',' ',' ','b'],
                                                                                             ['F',' ','n','n',' ',' ',' ',' '],
                                                                                             ['G','b','b',' ','b',' ',' ',' ']],False), "A2 à B1"

def test_deplacement_retournements():
    assert deplacement_retournements(grille_debut_de_partie, joueur_noir, (2,4), (7,4))==([[' ','1','2','3','4','5','6','7'],
                                                                                           ['A','n','n','n','n','n','n','n'],
                                                                                           ['B','n','n','n',' ','n','n','n'],
                                                                                           ['C',' ',' ',' ',' ',' ',' ',' '],
                                                                                           ['D',' ',' ',' ',' ',' ',' ',' '],
                                                                                           ['E',' ',' ',' ',' ',' ',' ',' '],# grille différente car elle a été modifié par la fonction déplacements éliminations
                                                                                           ['F','b','b','b','n','b','b','b'],
                                                                                           ['G','b','b','b','b','b','b','b']],False), "B4 à G4 mais case vide et chemin avec un pion"
    assert deplacement_retournements(grille_milieu_de_partie, joueur_noir, (1,3), (1,5)) == ([[' ','1','2','3','4','5','6','7'],
                                                                                              ['A','n','n','n','b','n','n',' '],
                                                                                              ['B','b','n',' ',' ','b',' ','n'],
                                                                                              ['C',' ',' ',' ',' ',' ',' ','n'],
                                                                                              ['D',' ',' ',' ',' ',' ','n','n'],# la même qu'à la fin de deplacement_eliminations
                                                                                              ['E',' ',' ',' ',' ',' ',' ','b'],
                                                                                              ['F',' ','n','n',' ',' ',' ',' '],
                                                                                              ['G','b','b',' ','b',' ',' ',' ']], False), "A3 à A5 mais case non vide aprés"
    assert deplacement_retournements(grille_milieu_de_partie, joueur_blanc, (2,1), (2,3)) == ([[' ','1','2','3','4','5','6','7'],
                                                                                               ['A','n','n','n','b','n','n',' '],
                                                                                               ['B',' ','b','b',' ','b',' ','n'],
                                                                                               ['C',' ',' ',' ',' ',' ',' ','n'],
                                                                                               ['D',' ',' ',' ',' ',' ','n','n'],
                                                                                               ['E',' ',' ',' ',' ',' ',' ','b'],
                                                                                               ['F',' ','n','n',' ',' ',' ',' '],
                                                                                               ['G','b','b',' ','b',' ',' ',' ']], True), "B1 à B3"
    assert deplacement_retournements(grille_milieu_de_partie, joueur_noir, (2,7), (2,4)) == ([[' ','1','2','3','4','5','6','7'],
                                                                                              ['A','n','n','n','b','n','n',' '],
                                                                                              ['B',' ','b','b','n','n',' ',' '],
                                                                                              ['C',' ',' ',' ',' ',' ',' ','n'],
                                                                                              ['D',' ',' ',' ',' ',' ','n','n'],
                                                                                              ['E',' ',' ',' ',' ',' ',' ','b'],
                                                                                              ['F',' ','n','n',' ',' ',' ',' '],
                                                                                              ['G','b','b',' ','b',' ',' ',' ']], True), "B7 à B4"
    assert deplacement_retournements(grille_milieu_de_partie, joueur_blanc, (5, 7), (3, 5)) == ([[' ','1','2','3','4','5','6','7'],
                                                                                                 ['A','n','n','n','b','n','n',' '],
                                                                                                 ['B',' ','b','b','n','n',' ',' '],
                                                                                                 ['C',' ',' ',' ',' ','b',' ','n'],
                                                                                                 ['D',' ',' ',' ',' ',' ','b','n'],
                                                                                                 ['E',' ',' ',' ',' ',' ',' ',' '],
                                                                                                 ['F',' ','n','n',' ',' ',' ',' '],
                                                                                                 ['G','b','b',' ','b',' ',' ',' ']], True), "E7 à C5"

def test_deplacement_eliminations_possibles():#ce test est pour la fonction éliminations de L'IA qui détermine les cases prenable à partir d'une case
    assert deplacement_eliminations_possibles(grille_debut_de_partie, (2, 4)) == [(6, 4)],"case B4 à F4"
    assert deplacement_eliminations_possibles(grille_debut_de_partie, (2, 7)) == [(6, 7),(6,3)],"case B7 à F7 et F3"
    assert deplacement_eliminations_possibles(grille_milieu_de_partie,(2,5))==[(2,2),(2,7),(4,7)],"case B5 à B2, B7 et D7"
    assert deplacement_eliminations_possibles(grille_milieu_de_partie, (4, 6)) == [],"case D6 aucune possibilités"
    assert deplacement_eliminations_possibles(grille_fin_de_partie, (1, 3)) == [(5, 3), (1, 5)]
    assert deplacement_eliminations_possibles(grille_fin_de_partie1, (1, 5)) == [(4, 2), (1, 3), (3, 7)]

def test_deplacement_retournements_possibles():#ce test est pour la fonction retournements de L'IA qui détermine les cases prenable à partir d'une case
    assert deplacement_retournements_possibles(grille_debut_de_partie, (2, 4)) == [],"pas de case en début de partie"
    assert deplacement_retournements_possibles(grille_milieu_de_partie,(2,3))==[(7,3)],""
    assert deplacement_retournements_possibles(grille_milieu_de_partie,(7,2))==[(5,2),(5,4)]
    assert deplacement_retournements_possibles(grille_milieu_de_partie, (1,4)) == [(3,4), (3, 6)]
    assert deplacement_retournements_possibles(grille_fin_de_partie,(5,1))==[(3,1),(3,3),(5,4)]
    assert deplacement_retournements_possibles(grille_fin_de_partie, (3,7)) == [(5,7),(3,1)]

def test_fin_de_partie():
    assert fin_de_partie(grille_debut_de_partie)==("il n'y a aucun joueur qui a remporté la partie",13,14), "on vient de commencer la partie."
    assert fin_de_partie(grille_milieu_de_partie)==("il n'y a aucun joueur qui a remporté la partie",8,11), "on n'a pas encore fini."
    assert fin_de_partie(grille_fin_de_partie1)==("Le joueur blanc a gagné",10,3), "victoire du joueur blanc."
    assert fin_de_partie(grille_fin_de_partie2) == ("Le joueur noir a gagné",3,10), "victoire du joueur noir."

def test_direction_de_case_possible():
    assert direction_de_case_possible((1,1),(1,2))==True,"test9"
    assert direction_de_case_possible((1,1),(7,7)) == True, "test11"
    assert direction_de_case_possible((5,5),(5,1)) == True, "test12"
    assert direction_de_case_possible((3,2),(5,2)) == True, "test13"
    assert direction_de_case_possible((5, 5), (4, 6)) == True, "test14"
    assert direction_de_case_possible((1, 1), (1, 1)) == False, "test14.5"
    assert direction_de_case_possible((1,1),(2,3))==False, "test15"
    assert direction_de_case_possible((1,1),(2,7)) == False, "test16"
    assert direction_de_case_possible((1,1),(7,2)) == False, "test17"
    assert direction_de_case_possible((5, 5),(1,7)) == False, "test18"

def test_distance_entre_deux_case():#vérifie que la distance entre 2 pions est supérieur à 1
    assert distance_entre_deux_case((2,2),(2,3))==False,"case en horizontale"
    assert distance_entre_deux_case((2, 2), (3, 2)) == False, "case à la verticale"
    assert distance_entre_deux_case((2, 2), (3, 3)) == False, "case en orthogonale"
    assert distance_entre_deux_case((2, 2), (2, 2)) == False, "ne pas rentrer la même case"
    assert distance_entre_deux_case((1,1),(1,3))==True,"case en horizontale"
    assert distance_entre_deux_case((1,1), (3,1)) == True, "case à la verticale"
    assert distance_entre_deux_case((1,1), (3,3)) == True, "case en orthogonale"

def test_chemin():#vérifie que le chemin entre 2 pions est vide
    assert chemin(grille_debut_de_partie,(1,1),(1,4))==False,"case A1 à A4 dans la première grille"
    assert chemin(grille_debut_de_partie, (2,1), (6,1)) == True, "case B1 à F1 dans la première grille"
    assert chemin(grille_milieu_de_partie, (2, 1), (2, 6)) == False, "case B1 à B6"
    assert chemin(grille_milieu_de_partie, (4, 6), (1, 6)) == False, "case D6 à A6"
    assert chemin(grille_milieu_de_partie, (1, 3), (1, 5)) == False, "case A3 à A5"
    assert chemin(grille_milieu_de_partie, (4, 6), (1, 3)) == True, "case D6 à A3"
    assert chemin(grille_milieu_de_partie, (6, 3), (7, 4)) == True, "case F3 à G4"
    assert chemin(grille_milieu_de_partie, (7, 4), (4, 7)) == True, "case G4 à D7"

def ensembles_de_test():# fonction qui exécutes est_dans_grille et est_au_bon_format, les fonctions de test_unitaire, les test_déplacements, et la fonction fin de partie
    print("début de test")
    test_est_dans_grille()
    test_est_au_bon_format()
    print("test de vérififation de la grille")
    test_distance_entre_deux_case()
    print("distance entre deux case terminé")
    test_direction_de_case_possible()
    print("direction de case terminé")
    test_chemin()
    print("chemin terminé")
    #test_contenu_de_case()
    #print("contenu de case terminé")
    test_deplacement_eliminations()
    print("test eliminations terminé")
    test_deplacement_eliminations_possibles()
    print("test eliminations possible terminé")
    test_deplacement_retournements()
    print("test retournement terminé")
    test_deplacement_retournements_possibles()
    print("test retournement possible terminé")
    test_fin_de_partie()
    print("tous les tests sont passés.")

#verification dans grille
def est_dans_grille(ligne, colonne, liste_de_ligne, nb_de_colonne):#teste les paramétres limites d'une grille
    if len(ligne)==1 and len(colonne)==1:#vérifications de la longueur
        if len(liste_de_ligne)==nb_de_colonne:#vérifications que la grille soit un carré
            if 49 <= ord(colonne) <= 55:#pour une colonne de 1 à 7
                if ligne in liste_de_ligne and 1<= int(colonne) <= nb_de_colonne:#si la ligne et la colonne sont possible alors...
                    return True#... c'est dans la grille
    return False

def est_au_bon_format(message):#teste la longueur des paramêtres et la nature de ces paramêtres
    if len(message)==2:
        debut = ['A','B','C','D','E','F','G']  # lettre utilisé pour le début des messages à modifier si la grille n'est pas en 7x7
        fin = ['1','2','3','4','5','6','7']
        if message[0] in debut and message[1] in fin :#on regarde si la lettre est possible et si le chiffre est compris dans l'intervalle des colonnes
            return True
    return False

 ###fonctions de saisie
def saisir_coordonnees(): #récupères les coordonnées numériques d'une case dans la grille
    ligne,colonne=saisir_messages() #on prend les lettres des lignes et on convertit les chiffres des colonnes en entiers
    if ligne=="" and colonne=="":
        return ligne, colonne

    y, x = (ord(ligne) - 64), int(colonne)  # on récupére les coordonnées de la case

    coordonnees=(y,x)# on récupére les coordonnées numériques de la case sous la forme (ligne,colonne)

    return coordonnees #puis on renvoie les coordonnées

def saisir_messages(): #récupération du messages d'entrée
    print("les lettres sont comprises entre A et G les chiffres entre 1 et 7, si vous voulez arrêter le mouvement ne rentrez rien.")
    message = input("Coordonnees d'une case : ")  # récupération de la case
    if len(message)<2:#si le message n'a pas la bonne longueur
        return  "",""
    ligne, colonne = message[0], message[1]  # décomposition de la case
    while not (est_au_bon_format(message)) and not(est_dans_grille(ligne, colonne,['A','B','C','D','E','F','G'], 7)):  # tant que ça n'est ni au bon format ni dans une grille 7x7... condition à modifier si nécessaire
        message = input("coordonnées invalides : ")  # ... on re-récupére...
        if len(message)<2:# on vérifie qu'il y ait la bonne longueur
            return "", ""
        ligne, colonne = message[0], message[1]  # ... on re-décompose...
    return ligne, int(colonne) #... et on renvoie

def fin_de_partie(grille):#dernière fonction de la partie
    vainqueur="il n'y a aucun joueur qui a remporté la partie"
    pion_blanc,pion_noir=afficher_grille(grille)
    if pion_noir<4:#on regarde si le nombre depion noir...
        vainqueur="Le joueur blanc a gagné"
    elif pion_blanc<4:#...  ou de pion blanc est inférieur à 4
        vainqueur = "Le joueur noir a gagné"
    return vainqueur,pion_blanc,pion_noir #puis on renvoie le vainqueur s'il y en a un

def decompte(grille):#compte le nombre de pions de chaque joueur
    nb_de_pion_blanc, nb_de_pion_noir = 0, 0
    #print(grille)
    for ligne in grille[1:]:  # parcours des lignes
        for colonne in ligne[1:]:  # parcours des colonnes
            if colonne == 'b':  # décompte des pions blanc
                nb_de_pion_blanc += 1
            if colonne == 'n':  # décompte des pions noir
                nb_de_pion_noir += 1
    return nb_de_pion_blanc, nb_de_pion_noir

###fonction de déplacement


def deplacement_eliminations(grille,joueur_courant,case_depart,case_arrivee):#fonction qui sert à déplacer un pion vers un autre pion qui va être éliminé
    pion = joueur_courant[0]
    changement=False#valeur qui sert à vérifier le changement
    i_x, i_y = determinations_des_variables(case_depart,case_arrivee)  # récupération des variables pour trouver la case juste avant
    ligne_de_depart,colonne_de_depart,ligne_darrivee,colonne_darrivee=case_depart[0],case_depart[1],case_arrivee[0],case_arrivee[1] #répartition des coordonnée
    case_avant_y, case_avant_x = ligne_darrivee - i_y, colonne_darrivee - i_x  # récupération de la case avant

    if grille[ligne_de_depart][colonne_de_depart]==pion and grille[ligne_darrivee][colonne_darrivee]!=pion:
        if chemin(grille,case_depart,case_arrivee)==True and distance_entre_deux_case(case_depart,case_arrivee)==True: #si le chemin est vide et qu'il y a distance entre les 2 cases...
            if grille[case_avant_y][case_avant_x] == ' ' and grille[ligne_de_depart][colonne_de_depart]!=grille[ligne_darrivee][colonne_darrivee]:#... et que la case d'arrivée est différentes de celle du départ et celle juste avant est vide...
                grille[ligne_de_depart][colonne_de_depart]=' '
                grille[ligne_darrivee][colonne_darrivee]=pion#on modifie la grille
                changement=True#et on modifie le Booléen
    return grille, changement

def deplacement_retournements(grille,joueur_courant,case_depart,case_arrivee):
    pion=joueur_courant[0]
    changement = False  # valeur qui sert à vérifier le changement
    i_x, i_y = determinations_des_variables(case_depart,case_arrivee)  # récupération des variables pour trouver la case juste avant
    ligne_de_depart, colonne_de_depart, ligne_darrivee, colonne_darrivee = case_depart[0], case_depart[1], case_arrivee[0], case_arrivee[1]  # répartition des coordonnées
    case_avant_y, case_avant_x = ligne_darrivee - i_y, colonne_darrivee - i_x  # récupération de la case avant
    if grille[ligne_de_depart][colonne_de_depart] == pion and grille[ligne_darrivee][colonne_darrivee] == ' ' and grille[case_avant_y][case_avant_x] != ' ':
        if chemin(grille, case_depart, (case_avant_y,case_avant_x)) == True :  # si le chemin est vide et que...
            if grille[case_avant_y][case_avant_x] != pion and grille[ligne_darrivee][colonne_darrivee] == ' ':  # ... la case d'arrivée est vides et et celle juste avant est différentes de celle du départ...
                grille[ligne_de_depart][colonne_de_depart] = ' '
                grille[case_avant_y][case_avant_x] = pion # on retourne le pion adverse
                grille[ligne_darrivee][colonne_darrivee] = pion  # on pose notre pion
                changement = True
    return grille, changement

###fonction d'assistance
def direction_de_case_possible(coordonnees1,coordonnees2): #vérifie si la case d'arrivée est dans une bonne direction
    nb_ligne=coordonnees2[0]-coordonnees1[0]#récupération du nombre de ligne entres les 2 cases
    if coordonnees1==coordonnees2:#pas 2 fois la même case
        return False
    elif coordonnees1[0]==coordonnees2[0] or coordonnees1[1]==coordonnees2[1]:#si les lignes ou les colonnes sont identiques entre les 2 cases
        return True
    elif coordonnees2[1]==coordonnees1[1]+nb_ligne or coordonnees2[1]==coordonnees1[1]-nb_ligne:
        return True
    else:
        return False

def distance_entre_deux_case(coordonnees1,coordonnees2):#Vérifie la distance entre 2 cases sup à 1
    dy,dx=abs(coordonnees1[0]-coordonnees2[0]),abs(coordonnees1[1]-coordonnees2[1])
    if dy>1 or dx>1:
        return True
    else:
        return False

def determinations_des_variables(case_depart,case_arrive):#détermines les variables de modifications de ligne et colonne pour les fonction chemin, déplacements et déplacements possibles
    i_x, i_y = 0, 0
    if case_depart[0] < case_arrive[0]:#si la ligne est en dessous i_y = 1
        i_y = 1
    if case_depart[0] > case_arrive[0]:#si la ligne est au dessus i_y = -1
        i_y = -1
    if case_depart[1] < case_arrive[1]:#si la colonne est à droite i_x = 1
        i_x = 1
    if case_depart[1] > case_arrive[1]:#si la colonne est à gauche i_x = -1
        i_x = -1
    return i_x, i_y

def chemin(grille,case_depart,case_arrive):# vérifie uniquement si le chemin est vide
    ligne,colonne=case_depart[0],case_depart[1]#récupération des coordonnées pour avancer
    if direction_de_case_possible(case_depart,case_arrive):# vérifications que la direction soit possible
        i_x, i_y=determinations_des_variables(case_depart,case_arrive)
        while grille[ligne][colonne]==' ' or (ligne,colonne)==case_depart:#tant que les cases sont vide
            ligne, colonne = ligne + i_y, colonne + i_x#avancer
            if (ligne,colonne)==case_arrive:#jusqu'à la case
                return True
    return False

def deplacement(joueur,grille,mouvement,case_depart, case_arrivee): #détermine quels fonction de déplacement sont a utiliser
    if mouvement=='E' :#déplacement par éliminations
        nouvel_grille,changement=deplacement_eliminations(grille,joueur,case_depart,case_arrivee)
    elif mouvement=='R':#déplacement par retournement
        nouvel_grille, changement = deplacement_retournements(grille, joueur, case_depart, case_arrivee)
    return nouvel_grille, changement

def parcours():#Récupère les coordonnées du parcours à efectuer
    case_depart, case_arrivee = saisir_coordonnees(), saisir_coordonnees()#Saisit les coordonnées en lettre et chiffre et converti en tuple
    while case_depart==("","") or case_arrivee==("",""):#Tant qu'il y a au moins une coordonnée incomplète
        print("réentrez les coordonnées (au moins 2 caractères) :")#les ressaisir
        case_depart, case_arrivee = saisir_coordonnees(), saisir_coordonnees()
    return case_depart, case_arrivee

def enchainement(joueur,nouvelle_grille,case_depart):#Permet les enchainement lors d'un déplacement avec retournement
    changement=False
    print("vous pouvez enchainer")
    case_arrivee=(0,0)#initialisation de la case_arrivee pour la boucle
    while case_arrivee!=("","") and case_depart!=("",""):
        if case_arrivee!=(0,0):
            grille,changement=deplacement(joueur,nouvelle_grille,"R",case_depart, case_arrivee)#Effectue le déplacement
            afficher_grille(grille)
        if changement==True:#Si le mouvement est effectué
            nouvelle_grille=grille
            case_depart=case_arrivee#réassignation de la case de départ
            changement=False
        case_arrivee = saisir_coordonnees()#re-saisie de coordonnées
        if changement==False and case_arrivee!=("",""):
            print("réentrez des coordonnées")
    return nouvelle_grille

def tour_de_jeu(joueur,grille):#Effectue un tour de jeu pour un joueur
    joueur_blanc[1], joueur_noir[1] = afficher_grille(grille)
    print("à votre tour joueur", joueur[0],"Si vous voulez : ")
    print("prendre un pion, taper : E, en retourner un ou plusieur taper : R.... ou rien si vous voulez arrêter la partie")
    mouvement = input("E ou R ?")
    changement = False
    while mouvement!='E' and mouvement!='R':
        if mouvement!='E' and mouvement!='R':
            fin=input("êtes vous sur de vouloir arrêter(o/n) ?")
            if fin=="o":
                return grille, joueur,"sortie"
        mouvement = input("E ou R ?")
    while changement==False:#tant que la grille n'est pas modifiée
        if mouvement=="R":#pour un déplacement par retournement
            case_depart=saisir_coordonnees()
            nouvel_grille=enchainement(joueur,grille,case_depart)#Effectuer l'enchainement
            changement=True
        if mouvement == "E":#pour un déplacement par élimination
            print("\nEntrez les coordonnées de la case de départ puis de la case d'arrivée")
            case_depart, case_arrivee = parcours()  # on rentre les 2 cases l'une aprés l'autre puis elle renvoie des tuples qui servent de coordonnées
            nouvel_grille, changement = deplacement(joueur, grille, mouvement, case_depart,case_arrivee)  # On essaie d'effectuer le déplacement
    joueur_blanc[1], joueur_noir[1] = decompte(grille)  # on compte les pions de chaque joueur
    print("vous avez fini votre tour joueur : ",joueur[0])
    return nouvel_grille,joueur,"continuer"

 #### CODE PRINCIPAL

#execution test ou tour de jeu

def menu_de_partie(joueur_blanc,joueur_noir):#sélection des paramétres de partie
    print("voulez vous lancer les test(taper 1), si vous voulez voir les infos du programmeur (taper 2) sinon vous choisissez de faire une partie.")
    test=input()
    if test=="1":
        ensembles_de_test()
    else:
        if test == "2":
            print("Les configurations de programme n'ont pas été assez pensé pour autre chose que du 7x7, le déplacement simple est possible avec le déplacement par éliminations mais pas sur la case à coté")
            print("Le déplacement par retournement demande la case de départ puis la case d'arrivée qui est située sur la case juste aprés le pion que l'on veut prendre.")
            pause=input("pour commencer appuyer sur entrée")
        party=input("joueur contre joueur tapez (A), joueur contre ordi taper (B), ordi contre ordi taper (C) :")
        print("\nLe joueur blanc est humain, c'est lui qui commence le joueur noir est l'ordi.")
        print("à quel moment voulez vous commencer ?")
        moment=input("début de partie (D), milieu de partie (M) et fin de partie (F) :")
        if moment==chr(68):# démarrage du début
            grille=grille_debut_de_partie[:]
        elif moment==chr(77):# démarrage du milieu de partie
            grille=grille_milieu_de_partie[:]
        elif moment==chr(70):#démarrage vers la fin de partie
            grille=grille_fin_de_partie[:]
        if party==chr(65):#partie joueur contre joueur
            return joueur_contre_joueur(grille, joueur_blanc, joueur_noir)
        elif party==chr(66):#partie joueur contre ordi
            return joueur_contre_ordi(grille, joueur_blanc, joueur_noir)
        elif party == chr(67):
            return ordi_contre_ordi(grille,joueur_blanc,joueur_noir)

def joueur_contre_joueur(grille,joueur_blanc,joueur_noir): # exécute une partie de joueur contre joueur
    etat_de_partie="continuer"
    while joueur_blanc[1]>=4 and joueur_noir[1]>=4 and etat_de_partie=="continuer":
        if etat_de_partie=="continuer" and joueur_blanc[1]>=4:#tant que le joueur veut continuer de jouer et qu'il y ait un nombre de pion supérieur à 4.
            nouvel_grille, joueur_blanc, etat_de_partie = tour_de_jeu(joueur_blanc, grille)
            grille = nouvel_grille # on modifie la grille
        if etat_de_partie=="continuer" and joueur_noir[1]>=4:#tant que le joueur veut continuer de jouer et qu'il y ait un nombre de pion supérieur à 4.
            nouvel_grille, joueur_noir, etat_de_partie = tour_de_jeu(joueur_noir, grille)
            grille = nouvel_grille # on modifie la grille
    return fin_de_partie(grille)#on vérifie s'il y a un vainqueur et on l'affiche

def deplacement_eliminations_possibles(grille,case_du_joueur):#détermine les déplacements éliminations possibles pour l'ordi
    liste_de_direction=[(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1),(0,1),(1,1)]#les huit directions possibles dans le sens des aiguilles d'une montre en partant de la demi
    direction_possible=[]#liste qui stockera les cases d'arrivée possible
    #afficher_grille(grille)
    for direction in liste_de_direction:
        recherche=(case_du_joueur[0]+direction[0],case_du_joueur[1]+direction[1])#initialisations de la variable tuple qui parcoures les cases à la recherche d'un pion
        while 1 <= recherche[0] <= 7 and 1 <= recherche[1] <= 7 and grille[recherche[0]][recherche[1]]==' ':
            recherche = (recherche[0] + direction[0], recherche[1] + direction[1])#parcours des cases possibles
        if 1 <= recherche[0] <= 7 and 1 <= recherche[1] <= 7:#Si la recherche est contenue dans le Tableau
            if grille[recherche[0]][recherche[1]]!=' ':#Si la case n'est pas vide, que la diprint(grille[recherche[0]][recherche[1]]!=grille[case_du_joueur[0]][case_du_joueur[1]])stances entre les 2 pions est de 1
                if distance_entre_deux_case(case_du_joueur,recherche)==True and grille[recherche[0]][recherche[1]]!=grille[case_du_joueur[0]][case_du_joueur[1]]:#et que le contenu des 2 cases est différents
                    direction_possible.append(recherche)
    return direction_possible #renvoie des cases d'arrivées possibles

def deplacement_retournements_possibles(grille,case_du_joueur):#détermine les déplacements retournements possibles pour l'ordi
    liste_de_direction=[(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1),(0,1),(1,1)]#les huit directions possibles dans le sens des aiguilles d'une montre en partant de la demi
    direction_possible=[]#liste qui stockera les cases d'arrivée possible
    #afficher_grille(grille)
    for direction in liste_de_direction:#parcours de la liste des directions
        recherche=(case_du_joueur[0] + direction[0],case_du_joueur[1] + direction[1])#initialisations de la variable qui parcoures les cases
        while 1 <= recherche[0] <= 7 and 1 <= recherche[1] <= 7 and grille[recherche[0]][recherche[1]]==' ':
            recherche = (recherche[0] + direction[0], recherche[1] + direction[1])#parcours des cases possibles
        case_apres=(recherche[0] + direction[0], recherche[1] + direction[1])#récupération de la case situé juste aprés
        if 1 <= case_apres[0] <= 7 and 1 <= case_apres[1] <= 7:#Si la recherche est contenue dans le Tableau
            if grille[case_apres[0]][case_apres[1]]==' ' :#Si la case aprés est vide et la case aprés n'est pas vide
                if grille[case_du_joueur[0]][case_du_joueur[1]]!=grille[recherche[0]][recherche[1]]:
                    direction_possible.append(case_apres)
    return direction_possible

def deplacement_retournements_de_lordi(grille,joueur_ordi,case_depart,case_arrivee):#même fonction retournements mais on suppose que les déplacements sont correct
    pion=joueur_ordi[0]
    #print(pion)
    i_x, i_y = determinations_des_variables(case_depart,case_arrivee)  # récupération des variables pour trouver la case juste avant
    ligne_de_depart, colonne_de_depart, ligne_darrivee, colonne_darrivee = int(case_depart[0]), int(case_depart[1]), int(case_arrivee[0]), int(case_arrivee[1])  # répartition des coordonnées

    case_avant_y, case_avant_x = ligne_darrivee - i_y, colonne_darrivee - i_x  # récupération de la case avant
    grille[ligne_de_depart][colonne_de_depart] = ' '
    grille[case_avant_y][case_avant_x] = pion # on retourne le pion adverse
    grille[ligne_darrivee][colonne_darrivee] = pion  # on pose notre pion

    return grille

def deplacement_eliminations_de_lordi(grille,joueur_ordi,case_depart,case_arrivee):#même fonction éliminations mais on suppose que les déplacements sont correct
    pion = joueur_ordi[0]
    #print(pion)
    ligne_de_depart,colonne_de_depart,ligne_darrivee,colonne_darrivee=int(case_depart[0]),int(case_depart[1]),int(case_arrivee[0]),int(case_arrivee[1]) #répartition des coordonnée

    grille[ligne_de_depart][colonne_de_depart] = ' ' #on quitte notre case
    grille[ligne_darrivee][colonne_darrivee] = pion #on élimine le pion adverse

    return grille

def enchainement_de_LIA(joueur_ordi, nouvel_grille, dernier_move):#effectue un déplacement avec enchainements si c'est encore possible
    parcours_retournement = deplacement_retournements_possibles(nouvel_grille,dernier_move) # ré-initialisation des case_arrivee pour la boucle
    while parcours_retournement != []:#tant qu'il y a un mouvement possible.
        prochain_move = random.choice(parcours_retournement) #choix du prochain mouvement au hasard
        print("L'ordinateur a joué ", chr(64 + dernier_move[0]), dernier_move[1], " à ", chr(64 + prochain_move[0]),prochain_move[1], " en enchainement.")
        nouvel_grille= deplacement_retournements_de_lordi( nouvel_grille, joueur_ordi, dernier_move, prochain_move) #mise en oeuvre du prochain mouvement
        parcours_retournement = deplacement_retournements_possibles(nouvel_grille, prochain_move) # ré-initialisation des case_arrivee pour la boucle
        dernier_move=prochain_move # nouvelle case de départ
    return nouvel_grille

def jeux_de_lordinateur(grille,joueur_ordi):#détermine les jeux possibles pour l'ordinateur
    parcours_retournement,parcours_elimination=[],[]
    i_ligne,pion  = 1, joueur_ordi[0]
    for y in grille[1:]:
        i_colonne=1
        for x in y[1:]:#on parcours chaque case du tableau
            if grille[i_ligne][i_colonne]==pion:#si le pion est celui du joueur
                retournement_possible = deplacement_retournements_possibles(grille,(i_ligne, i_colonne))#récupération des déplacements possibles
                elimination_possible = deplacement_eliminations_possibles(grille, (i_ligne, i_colonne))
                for move in retournement_possible:#répartie les mouvements dans leur liste respective
                    parcours_retournement=parcours_retournement+[((i_ligne,i_colonne),move)]
                for move in elimination_possible:
                    parcours_elimination=parcours_elimination+[((i_ligne,i_colonne),move)]
            i_colonne += 1#incrémentation  colonnes
        i_ligne += 1#incrémentation des lignes
    return parcours_retournement,parcours_elimination

def mouvement_possible(parcours_retournement, parcours_elimination): #vérifie qu'il y ait des mouvements possibles pour un pion
    mouvement = []
    if parcours_retournement!=[]:#vérifie qu'il y a des retournements possibles
        mouvement.append("RE")
    if parcours_elimination!=[]:#vérifie qu'il y a des éliminations possibles
        mouvement.append("EL")
    #print(mouvement)
    return mouvement

def tour_ordi(grille,joueur_ordi, joueur_humain):#tour de l'ordinateur face au joueur.
    parcours_retournement, parcours_elimination = jeux_de_lordinateur(grille,joueur_ordi)#détermine les jeux possibles pour l'ordinateur
    liste_de_mouvement=mouvement_possible(parcours_retournement, parcours_elimination)
    if liste_de_mouvement == []:#si aucun déplacement possibles
        print("l'ordinateur n'a pas joué")
        return grille, joueur_ordi
    else:
        #depl=random.choice(liste_de_mouvement)#choix du types de déplacement aléatoirement
        if (joueur_ordi[1] >= joueur_humain[1] or "RE" not in liste_de_mouvement) and "EL" in liste_de_mouvement:#si l'ordi a plus de pion que l'humain ou si il n'y a pas de déplacement par retournement
            move=random.choice(parcours_elimination)#choix du parcours à effectuer
            nouvelle_grille=deplacement_eliminations_de_lordi(grille,joueur_ordi,move[0],move[1])#mouvement de l'ordinateur
            print("L'ordinateur a joué ", chr(64 + move[0][0]), move[0][1], " à ", chr(64 + move[1][0]), move[1][1], " en élimination.")
        elif joueur_ordi[1] < joueur_humain[1]:  # si l'ordi a moins de pion, ou autant que l'humain il y a déplacement par retournement
            move = random.choice(parcours_retournement)#choix du parcours à effectuer
            nouvelle_grille = deplacement_retournements_de_lordi(grille, joueur_ordi, move[0], move[1])#premier mouvement de l'ordinateur
            print("L'ordinateur a joué ", chr(64 + move[0][0]), move[0][1], " à ", chr(64 + move[1][0]),move[1][1], " en retournement.")
            nouvelle_grille = enchainement_de_LIA(joueur_ordi, nouvelle_grille,  move[1])#enchainements si possibilités
        return nouvelle_grille, joueur_ordi, joueur_humain

def joueur_contre_ordi(grille, joueur_blanc, joueur_noir): #partie de joueur contre ordi
    etat_de_partie = "continuer"
    joueur_humain, joueur_ordi = joueur_blanc[:], joueur_noir[:]
    while joueur_humain[1] >= 4 and joueur_ordi[1] >= 4 and etat_de_partie == "continuer":
        if etat_de_partie == "continuer" and joueur_humain[1] >= 4:  # tant que le joueur veut continuer de jouer et qu'il y ait un nombre de pion supérieur à 4.
            nouvel_grille, joueur_humain, etat_de_partie = tour_de_jeu(joueur_humain, grille)
            joueur_humain[1], joueur_ordi[1] = decompte(nouvel_grille)
            grille = nouvel_grille  # on modifie la grille 
        if etat_de_partie == "continuer" and joueur_ordi[1] >= 4: #tour de l'ordinateur
            nouvel_grille, joueur_ordi = tour_ordi(grille, joueur_ordi, joueur_humain)
            grille = nouvel_grille #l'ordi modifie la grille
    return fin_de_partie(grille)

def ordi_contre_ordi(grille, joueur_blanc, joueur_noir):  # partie de joueur contre ordi
    joueur_blanc[1], joueur_noir[1] = afficher_grille(grille)  # affichage et recompte des pions du joueur
    print("tour du joueur BLANC")
    etat_de_partie = input(" voulez vous continuer ? (Enter/n)")
    while joueur_blanc[1] >= 4 and joueur_noir[1] >= 4 and etat_de_partie != "n":
        if etat_de_partie != "n" and joueur_blanc[1] >= 4:  # tour de l'ordinateur
            nouvel_grille, joueur_blanc, joueur_noir = tour_ordi(grille, joueur_blanc, joueur_noir)
            grille = nouvel_grille  # l'ordi modifie la grille
            joueur_blanc[1], joueur_noir[1] = afficher_grille(grille)#affichages et recompte des pions
            print("tour du joueur NOIR")
            etat_de_partie = input(" voulez vous continuer ? (Enter/n)")
        if etat_de_partie != "n" and joueur_noir[1] >= 4 :  # tour de l'ordinateur
            nouvel_grille, joueur_noir, joueur_blanc = tour_ordi(grille, joueur_noir, joueur_blanc)
            grille = nouvel_grille  # l'ordi modifie la grille
            joueur_blanc[1], joueur_noir[1] = afficher_grille(grille)  # affichage et recompte des pions du joueur
            if joueur_blanc[1] >= 4 :
                print("tour du joueur BLANC")
                etat_de_partie = input(" voulez vous continuer ? (Enter/n)")
    return fin_de_partie(grille)

print(menu_de_partie(joueur_blanc,joueur_noir))