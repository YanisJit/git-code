num1 = 6
operator= "+"
num2 = 18
def calcul(num1, operator, num2):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        return num1 / num2
    else : 
        return " operator non valide"
print(calcul(num1, operator, num2))