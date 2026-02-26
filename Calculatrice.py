#focntion pour faire la somme de deux nombres
def addition(a, b):
    return a + b

#fonction pour faire la soustraction de deux nombres
def soustraction(a, b):
    return a - b

#fonction pour diviser deux nombres a et b avec contrôle de saisie de b
def division(a, b):
    if b == 0:
        raise ValueError("La division par zéro est impossible.")
    return a / b
