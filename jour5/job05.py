L = [1 , 2 , 3 , 4 , 5]
print(L[1])
def remplacer_par_somme(L): 
    if len(L) >= 5: 
        L[3]= L [2] + L [4]
    else : 
        print("la liste est trop courte pour effectuer l'opperation")
    return L 
L = remplacer_par_somme(L)
print("Nouvelle liste: " , L)
print(L[-1])