import random

case_vide = " "
plateau = [case_vide for i in range(9)]
joueur = "X"

def afficher_grille(plateau):
    print("-------------")
    for i in range(0, 9, 3):
        print(f"| {plateau[i]} | {plateau[i+1]} | {plateau[i+2]} |")
        print("-------------")

def verifier_victoire(plateau):
    combos = [
        [0,1,2], [3,4,5], [6,7,8],  
        [0,3,6], [1,4,7], [2,5,8],  
        [0,4,8], [2,4,6]            
    ]
    for a, b, c in combos:
        if plateau[a] != case_vide and plateau[a] == plateau[b] == plateau[c]:
            return True
    return False


def ia(board, signe, niveau):
    adversaire = 'O' if signe == 'X' else 'X'

    combos = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

  
    if niveau == "1":
        coups_possibles = [i for i in range(9) if board[i] == case_vide]
        return random.choice(coups_possibles)

   
    if niveau == "2":
        
        for combo in combos:
            a, b, c = combo
            trio = [board[a], board[b], board[c]]
            if trio.count(adversaire) == 2 and trio.count(case_vide) == 1:
                return combo[trio.index(case_vide)]

       
        if board[4] == case_vide:
            return 4

        coups_possibles = [i for i in range(9) if board[i] == case_vide]
        return random.choice(coups_possibles)

   
    if niveau == "3":
       
        for combo in combos:
            a, b, c = combo
            trio = [board[a], board[b], board[c]]
            if trio.count(signe) == 2 and trio.count(case_vide) == 1:
                return combo[trio.index(case_vide)]

       
        for combo in combos:
            a, b, c = combo
            trio = [board[a], board[b], board[c]]
            if trio.count(adversaire) == 2 and trio.count(case_vide) == 1:
                return combo[trio.index(case_vide)]

        
        if board[4] == case_vide:
            return 4

        
        for i in [0, 2, 6, 8]:
            if board[i] == case_vide:
                return i

       
        for i in range(9):
            if board[i] == case_vide:
                return i

   
    coups_possibles = [i for i in range(9) if board[i] == case_vide]
    if coups_possibles:
        return random.choice(coups_possibles)
    else:
        return 0


mode = input("Voulez-vous jouer contre un autre joueur (1) ou contre l'IA (2) ? ")
niveau = None
if mode == "2":
    print("Choisissez le niveau de difficulté :")
    print("1 - Débutant\n2 - Intermédiaire\n3 - Expert")
    niveau = input("Votre choix : ")

while True:
    afficher_grille(plateau)

    if joueur == "X":
        try:
            choix_joueur = int(input("Joueur X, entrez une case (1-9) : "))
        except ValueError:
            print("Entrée invalide, entrez un nombre entre 1 et 9.")
            continue

        while choix_joueur < 1 or choix_joueur > 9 or plateau[choix_joueur - 1] != case_vide:
            choix_joueur = int(input("Case invalide ou déjà prise, choisissez à nouveau (1-9) : "))

        plateau[choix_joueur - 1] = joueur

    else:
        if mode == "1":
            try:
                choix_joueur = int(input("Joueur O, entrez une case (1-9) : "))
            except ValueError:
                print("Entrée invalide, entrez un nombre entre 1 et 9.")
                continue

            while choix_joueur < 1 or choix_joueur > 9 or plateau[choix_joueur - 1] != case_vide:
                choix_joueur = int(input("Case invalide ou déjà prise, choisissez à nouveau (1-9) : "))

            plateau[choix_joueur - 1] = joueur
        else:
            choix_mrrobot = ia(plateau, joueur, niveau)
            print(f"mrrobot joue en case {choix_mrrobot + 1}")
            plateau[choix_mrrobot] = joueur

   
    if verifier_victoire(plateau):
        afficher_grille(plateau)
        print(f"Le joueur {joueur} gagne !")
        break

   
    if case_vide not in plateau:
        afficher_grille(plateau)
        print("Match nul !")
        break

    
    joueur = "O" if joueur == "X" else "X"