def note(liste_notes):
    notes_corrigees = []

    for note in liste_notes:
        if note >= 40:
            print(f"Note originale : {note} → L'élève a réussi.")
            prochain_multiple = ((note // 5) + 1) * 5
            difference = prochain_multiple - note

            if difference < 3:
                print(f"Arrondi à {prochain_multiple} car différence = {difference} < 3")
                notes_corrigees.append(prochain_multiple)
            else:
                print(f"Pas d'arrondi, différence = {difference} ≥ 3")
                notes_corrigees.append(note)
        else:
            print(f"Note originale : {note} → L'élève a échoué, note conservée.")
            notes_corrigees.append(note)

    return notes_corrigees

# Appel de la fonction et affichage
resultats = note([73, 67, 38, 33])
print("Notes corrigées :", resultats)