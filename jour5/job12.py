ma_liste= [15,7,90,25,2]
def trier_liste(liste):
    triee=[]
    while liste:
        petit = min(liste)
        triee.append(petit)
        liste.remove(petit)
    return triee
ma_liste= trier_liste(ma_liste)
print(ma_liste)