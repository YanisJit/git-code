ma_liste = [8 , 24 , 27 , 48 , 2 , 16 , 9 , 7 , 84 , 91]
somme_paires= 0
somme_impaires= 0
for nombre in ma_liste:
    if nombre %2==0:
        somme_paires+= nombre 
    else: 
        somme_impaires+= nombre 
print("somme des nombres paires:" , somme_paires)
print("somme des nombres imapires:" , somme_impaires)