def verifier_pair_ou_impair(nombre):
    if isinstance(nombre, int) and nombre >= 0:
        if nombre % 2 == 0:
            print(f"{nombre} est un nombre pair.")
        else:
            print(f"{nombre} est un nombre impair.")
    else:
        print(f"{nombre} n'est pas un entier positif.")
verifier_pair_ou_impair(10)      # pair
verifier_pair_ou_impair(7)       # impair
verifier_pair_ou_impair(-4)      # non valide
verifier_pair_ou_impair(0)       # pair
verifier_pair_ou_impair(3.5)     # non valide
verifier_pair_ou_impair("8")     # non valide