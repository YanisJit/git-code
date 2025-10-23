# Initialisation des variables
montant_investissement = 10000  # Exemple : 10 000 euros au départ
taux_rendement = 5               # en pourcentage (%)

# Calcul et affichage du gain annuel initial
gain_annuel = montant_investissement * (taux_rendement / 100)
print(f"Gain annuel initial : {gain_annuel:.2f} €")

# L’investisseur augmente son capital de 5 000 euros
montant_investissement += 5000

# Le taux de rendement augmente de 2%
taux_rendement += 2

# Calcul et affichage du nouveau gain annuel
gain_annuel = montant_investissement * (taux_rendement / 100)
print(f"Gain annuel après augmentation du capital et du taux : {gain_annuel:.2f} €")

# L’investisseur retire 10% du montant total
montant_investissement *= 0.90  # Retrait de 10%

# Le rendement diminue de 1%
taux_rendement -= 1

# Calcul du montant final et du nouveau gain
gain_annuel = montant_investissement * (taux_rendement / 100)

print(f"Montant final après retrait : {montant_investissement:.2f} €")
print(f"Nouveau gain annuel après retrait et diminution du rendement : {gain_annuel:.2f} €")