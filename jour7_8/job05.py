def distance_parcourue(nombre_marche, hauteur_marche):
    distance_un_trajet_en_cm= nombre_marche* hauteur_marche
    distance_un_trajet_en_m= distance_un_trajet_en_cm/100
    distance_jour= distance_un_trajet_en_m *10
    distance_par_semaine = distance_jour * 7
    print(f"Pour {nombre_marche} marches de {hauteur_marche} cm, le gardien parcourt {distance_par_semaine:.2f} m par semaine.")

# Appel de la fonction avec des valeurs
distance_parcourue(50, 17)