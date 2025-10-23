Alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


msg = input("Donner un message à chiffrer : ")

msg = msg.upper()

key = int(input("Donner la clé de décalage : "))


chiffrer = ''

for i in msg:

    if i in Alphabet:

        chiffrer += Alphabet[(Alphabet.index(i) + key) % 26]

    else:

        chiffrer += i  # on garde les caractères non-alphabétiques tels quels


print("Message chiffré :", chiffrer)  