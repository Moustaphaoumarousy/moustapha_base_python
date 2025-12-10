# Les fonctions en Python
# Definition d'une fonction
def saluer(nom):
    """Affiche un message de salutation."""
    print("Bonjour,", nom + "!")
# Appel de la fonction
saluer("Alice")
saluer("Bob")
# Fonction avec valeur de retour
def additionner(a, b):
    """Retourne la somme de a et b."""
    return a + b
resultat = additionner(5, 3)
print("La somme de 5 et 3 est:", resultat)

# Fonction avec parametres par defaut
def saluer_personnalise(nom, message="Bonjour"):
    """Affiche un message de salutation personnalise."""
    print(message + ",", nom + "!")
saluer_personnalise("Alice")  # Utilise le message par defaut
saluer_personnalise("Bob", "Salut")  # Utilise un message personnalise
# Fonction avec un nombre variable d'arguments
def afficher_nombres(*nombres):
    """Affiche une liste de nombres."""
    for nombre in nombres:
        print(nombre, end=' ')
    print()
afficher_nombres(1, 2, 3)
afficher_nombres(10, 20, 30, 40, 50)
# Fonction avec des arguments nommes
def afficher_info(nom, age, ville):
    """Affiche les informations d'une personne."""
    print("Nom:", nom)
    print("Age:", age)
    print("Ville:", ville)
afficher_info(nom="Alice", age=30, ville="Kedougou")
# Fonction recursive
def factorielle(n):
    """Retourne la factorielle de n."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorielle(n - 1)
print("La factorielle de 5 est:", factorielle(5))
print("La factorielle de 0 est:", factorielle(0))

# Fonction lambda (fonction anonyme)
carre = lambda x: x * x
print("Le carre de 4 est:", carre(4))
print("Le carre de 7 est:", carre(7))

# Utilisation de la fonction map avec une fonction lambda
nombres = [1, 2, 3, 4, 5]
carres = list(map(lambda x: x * x, nombres))
print("Les carres des nombres sont:", carres)
# Utilisation de la fonction filter avec une fonction lambda
pairs = list(filter(lambda x: x % 2 == 0, nombres))
print("Les nombres pairs sont:", pairs)

# instructions de passage dans une fonction
def ma_fonction():
    print("Ceci est une fonction.")
    return  # termine l'execution de la fonction

ma_fonction()
# instruction pass (ne fait rien, utile comme placeholder)
def fonction_vide():
    pass  # A completer plus tard   
fonction_vide()
print("Fin du programme.")

# Variables globales et locales
x = 10  # variable globale
def ma_fonction():
    y = 5  # variable locale
    print("Variable locale y:", y)
    print("Variable globale x:", x)
ma_fonction()
print("Variable globale x en dehors de la fonction:", x)
# print("Variable locale y en dehors de la fonction:", y)  # Provoque une erreur
# Modifier une variable globale dans une fonction
compteur = 0  # variable globale
def incrementer():
    global compteur  # Indique que l'on utilise la variable globale
    compteur += 1
incrementer()
incrementer()
print("Compteur apres deux appels a incrementer():", compteur)  # Affiche 2
# Variable non locale (dans une fonction imbriquee)
def fonction_externe():
    x = 20  # variable locale a fonction_externe
    def fonction_interne():
        nonlocal x  # Indique que l'on utilise la variable de la fonction parente
        x += 5
        print("Variable x dans fonction_interne:", x)
    fonction_interne()
    print("Variable x dans fonction_externe apres appel a fonction_interne:", x)    
fonction_externe()
# print("Variable x en dehors de toute fonction:", x)  # Affiche 10
print("Variable globale x en dehors de toute fonction:", x)  # Affiche 10   
print("Fin du programme.")
print("Fin du programme.")

# *args et **kwargs dans les fonctions
def afficher_arguments(*args, **kwargs):
    """Affiche les arguments positionnels et nommes."""
    print("Arguments positionnels (args):", args)
    print("Arguments nommes (kwargs):", kwargs) 
afficher_arguments(1, 2, 3, nom="Alice", age=30)
afficher_arguments("a", "b", ville="Paris", pays="France")
afficher_arguments()  # Appel sans arguments   
print("Fin du programme.")

# fonction de premier ordre (peut etre passee en argument)
def appliquer_fonction(fonction, valeur):
    """Applique une fonction a une valeur et retourne le resultat."""
    return fonction(valeur)
resultat = appliquer_fonction(lambda x: x * x, 5)
print("Le carre de 5 est:", resultat)
resultat = appliquer_fonction(str, 123)
print("La conversion de 123 en chaine est:", resultat)

# fonctions lambda 
# sont des fonctions anonymes, souvent utilisees pour des operations simples
# Exemple d'une fonction lambda pour additionner deux nombres
addition = lambda a, b: a + b
print("La somme de 3 et 4 est:", addition(3, 4))
# Exemple d'une fonction lambda pour verifier si un nombre est pair
est_pair = lambda x: x % 2 == 0
print("4 est pair?", est_pair(4))
print("5 est pair?", est_pair(5))
# Utilisation de fonctions lambda avec map et filter
nombres = [1, 2, 3, 4, 5]
carres = list(map(lambda x: x * x, nombres))
print("Les carres des nombres sont:", carres)
pairs = list(filter(lambda x: x % 2 == 0, nombres))
print("Les nombres pairs sont:", pairs)

# fonction de cartographie, de filtrage et de reduction
from functools import reduce
# Exemple avec map
nombres = [1, 2, 3, 4, 5]
carres = list(map(lambda x: x * x, nombres))
print("Les carres des nombres sont:", carres)
# Exemple avec filter
pairs = list(filter(lambda x: x % 2 == 0, nombres))
print("Les nombres pairs sont:", pairs)
# Exemple avec reduce
somme = reduce(lambda a, b: a + b, nombres)
print("La somme des nombres est:", somme)

# fonctions internes (imbriquees)
def fonction_externe(x):   
    """Fonction externe qui contient une fonction interne."""
    def fonction_interne(y):
        """Fonction interne qui ajoute 5 a y."""
        return y + 5
    return fonction_interne(x)  # Appel de la fonction interne avec x   
resultat = fonction_externe(10)
print("Le resultat de fonction_externe(10) est:", resultat)

# fonctions wrapper and logging
def logger(fonction):
    """Decorator qui logge l'appel d'une fonction."""
    def wrapper(*args, **kwargs):
        print(f"Appel de la fonction {fonction.__name__} avec les arguments {args} et {kwargs}")
        resultat = fonction(*args, **kwargs)
        print(f"La fonction {fonction.__name__} a retourne: {resultat}")
        return resultat
    return wrapper
@logger
def additionner(a, b):
    """Retourne la somme de a et b."""
    return a + b
resultat = additionner(3, 4)
print("Le resultat de additionner(3, 4) est:", resultat)

# decorateurs avec arguments
def repeat(n):
    """Decorator qui repete l'appel d'une fonction n fois."""
    def decorator(fonction):
        def wrapper(*args, **kwargs):
            for _ in range(n):
                resultat = fonction(*args, **kwargs)
            return resultat
        return wrapper
    return decorator
@repeat(3)
def dire_bonjour(nom):
    """Affiche un message de salutation."""
    print("Bonjour,", nom + "!")
dire_bonjour("Alice")
dire_bonjour("Bob") 
