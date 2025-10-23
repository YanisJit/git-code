ma_liste = [8 , 24 , 48 , 2 , 16]
compteur=0
for nombre in ma_liste:
    if nombre %3 ==0:
        compteur +=1
print ("nombre de multiple de 3 :" , compteur)