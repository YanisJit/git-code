def time_to_text(minutes):
    if isinstance(minutes, int) and minutes >= 0:
        heures = minutes // 60
        reste_minutes = minutes % 60
        print(f"{heures} heures et {reste_minutes} minutes")
    else:
        print("Veuillez entrer un nombre entier positif de minutes.")
time_to_text(150)   # Affiche : 2 heures et 30 minutes
time_to_text(45)    # Affiche : 0 heures et 45 minutes
time_to_text(0)     # Affiche : 0 heures et 0 minutes
time_to_text(-10)   # Affiche : Veuillez entrer un nombre entier positif de minutes.