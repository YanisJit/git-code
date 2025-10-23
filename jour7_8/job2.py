def draw_triangle(hauteur):
    for i in range(hauteur):
        espaces = hauteur - i - 1
        print(" " * espaces, end="")  # espaces avant la ligne

        if i == 0:
            print("/\\")  # sommet du triangle
        elif i == hauteur - 1:
            # base du triangle avec _
            print("/" + "_" * (2 * i) + "\\")
        else:
            # lignes intermédiaires avec espaces à l'intérieur
            print("/" + " " * (2 * i) + "\\")
draw_triangle(5)