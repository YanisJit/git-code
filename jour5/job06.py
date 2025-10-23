ma_liste= [10 , 20 , 30, 40 , 50]
print(ma_liste)
if len(ma_liste) > 1:
    ma_liste[0], ma_liste[-1]= ma_liste[-1], ma_liste[0]
print(ma_liste)