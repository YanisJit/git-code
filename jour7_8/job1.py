def draw_rectangle(width, height):
    if width < 2 or height < 2:
        print("Largeur et hauteur minimum 2.")
        return

    # Ligne du haut
    print("|" + "-" * width + "|")

    # Lignes du milieu (height - 2)
    for _ in range(height - 2):
        print("|" + " " * width + "|")

    # Ligne du bas
    if height > 1:
        print("|" + "-" * width + "|")
draw_rectangle(10, 3)