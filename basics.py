# ceci est un commentaire. Il ne sera pas execute.
print("Bonjour le monde!")  # Affiche un message a l'ecran

""" Il s'agit d'un commentaire
sur plusieurs lignes."""

name = input("Quel est votre nom? ")  # Demande le nom de l'utilisateur
print("Bonjour, "+ name + "!")  # Salue l'utilisateur par son nom

# afficher des variable multiples
s = "Alice"
age = 30
ville = "Kedougou"
print(s, "a", age, "ans et habite a", ville + ".")

# prendre plusieurs entrees
prenom, nom = input("Entrez votre prenom et nom: ").split()
print("Bonjour, " + prenom + " " + nom + "!")

x, y, z= input("Entrez trois nombres: ").split()
print("Vous avez entre:", x, y, z)

# convertir le type de variable
a = input("Entrez un nombre: ")  # a est une chaine de caracteres
a = int(a)  # conversion de a en entier
b = input("Entrez un autre nombre: ")
b = float(b)  # conversion de b en nombre a virgule flottante
print("La somme de a et b est:", a + b)
#ou bien
a = int(input("Entrez un nombre: "))  # conversion directe en entier
b = float(input("Entrez un autre nombre: "))  # conversion directe en flottant
print("La somme de a et b est:", a + b)
# ou encore
a, b = map(int, input("Entrez deux nombres: ").split())  # conversion en entiers
print("La somme de a et b est:", a + b)

# afficher le type d'une variable
x = 5
print(type(x))  # Affiche <class 'int'>
y = 3.14
print(type(y))  # Affiche <class 'float>

# les types de donnees en Python
# int: entier
a = 10
print(type(a))  # Affiche <class 'int'>
# float: nombre a virgule flottante
b = 3.14
print(type(b))  # Affiche <class 'float'>
# str: chaine de caracteres
c = "Bonjour"
print(type(c))  # Affiche <class 'str'>
# bool: booleen (True ou False)
d = True
print(type(d))  # Affiche <class 'bool'>
# list: liste
e = [1, 2, 3, 4, 5]
print(type(e))  # Affiche <class 'list'>
# tuple: tuple (immutable)
f = (1, 2, 3)
print(type(f))  # Affiche <class 'tuple'>
# dict: dictionnaire
g = {"nom": "Alice", "age": 30}
print(type(g))  # Affiche <class 'dict'>
# set: ensemble (unique et non ordonne)
h = {1, 2, 3, 4, 5}
print(type(h))  # Affiche <class 'set'>
# NoneType: type special representant l'absence de valeur
i = None
print(type(i))  # Affiche <class 'NoneType'>
# complex: nombre complexe
j = 2 + 3j
print(type(j))  # Affiche <class 'complex'>
# bytes: donnees binaires immutables
k = b"Hello"
print(type(k))  # Affiche <class 'bytes'>

# suppression de variables
X = 10
print(X)  # Affiche 10
del X  # Supprime la variable x
# print(x)  # Provoque une erreur car x n'existe plus

# Operateurs de base
a = 10
b = 3
print("Addition:", a + b)        # Addition
print("Soustraction:", a - b)     # Soustraction
print("Multiplication:", a * b)    # Multiplication
print("Division:", a / b)         # Division
print("Division entiere:", a // b) # Division entiere
print("Modulo:", a % b)           # Reste de la division
print("Puissance:", a ** b)       # Exponentiation
print("Negation:", -a)            # Negation
print("Comparaison egalite:", a == b)  # Egalite
print("Comparaison different:", a != b) # Different
print("Comparaison superieur:", a > b)  # Superieur
print("Comparaison inferieur:", a < b)  # Inferieur
print("Comparaison superieur ou egal:", a >= b) # Superieur ou egal
print("Comparaison inferieur ou egal:", a <= b)  # Inferieur ou egal
print("Et logique:", a > 5 and b < 5)  # Et logique
print("Ou logique:", a > 5 or b > 5)   # Ou logique
print("Non logique:", not(a > 5))      # Non logique
print("Identite (meme objet):", a is b)  # Identite
print("Non identite (objets differents):", a is not b)  # Non identite
print("Operateur binaire ET:", a & b)  # Binaire ET
print("Operateur binaire OU:", a | b)   # Binaire OU
print("Operateur binaire XOR:", a ^ b)  # Binaire XOR
print("Decalage binaire a gauche:", a << 1)  # Decalage a gauche
print("Decalage binaire a droite:", a >> 1)  # Decalage a droite

# Mot cles reserves
# False      await      else       import     pass
# None       break      except     in         raise
# True       class      finally    is         return
# and        continue   for        lambda     try
# as         def        from       nonlocal   while
# assert     del        global     not        with
# async      elif       if         or         yield
# Ne peuvent pas etre utilises comme noms de variables ou de fonctions
# car ils ont une signification speciale en Python.

# Structures conditionnelles
age = int(input("Entrez votre age: "))
if age < 18:
    print("Vous etes mineur.")
elif age == 18:
    print("Vous venez d'atteindre la majorite.")
else:
    print("Vous etes majeur.")
    
# Structure conditionnelle imbriquee
note = float(input("Entrez votre note: "))
if note >= 0 and note <= 20:
    if note >= 16:
        print("Excellent!")
    elif note >= 14:
        print("Tres bien!")
    elif note >= 12:
        print("Bien!")
    elif note >= 10:
        print("Passable.")
    else:
        print("Echec.")
else:
    print("Note invalide. Elle doit etre entre 0 et 20.")
    
# Operateur ternaire
age = int(input("Entrez votre age: "))
statut = "mineur" if age < 18 else "majeur" # Affectation conditionnelle
print("Vous etes", statut + ".")
# ou bien
age = int(input("Entrez votre age: "))
print("Vous etes", "mineur" if age < 18 else "majeur" + ".")
# ou encore
age = int(input("Entrez votre age: "))
print("Vous etes " + ("mineur." if age < 18 else "majeur."))

# Boucles
# Boucle while
i = 1
while i <= 5:
    print("Iteration", i)
    i += 1  # Equivalent a i = i + 1
print("Boucle terminee.")   
# Boucle for
for j in range(1, 6):  # De 1 a 5 inclus
    print("Iteration", j)
print("Boucle terminee.")
# Boucle for avec liste
fruits = ["pomme", "banane", "orange"]
for fruit in fruits:
    print("J'aime les", fruit + "s.")
print("Boucle terminee.")
# Boucle for avec dictionnaire
etudiant = {"nom": "Alice", "age": 30, "ville": "Kedougou"}
for cle, valeur in etudiant.items():
    print(cle + ":", valeur)
print("Boucle terminee.")
# Boucle for avec enumerate
fruits = ["pomme", "banane", "orange"]
for index, fruit in enumerate(fruits):
    print("Fruit", index + 1, ":", fruit)
print("Boucle terminee.")
# Boucle for avec zip
noms = ["Alice", "Bob", "Charlie"]
ages = [30, 25, 35]
for nom, age in zip(noms, ages):
    print(nom + " a", age, "ans.")
print("Boucle terminee.")
# Boucle for avec comprehension de liste
cubes = [x**3 for x in range(1, 6)]  # Liste des cubes de 1 a 5
print("Cubes de 1 a 5:", cubes)
# Boucle for avec comprehension de dictionnaire
carres = {x: x**2 for x in range(1, 6)}  # Dictionnaire des carres de 1 a 5
print("Carres de 1 a 5:", carres)   
# Boucle for avec comprehension de set
carrés = {x**2 for x in range(1, 6)}  # Set des carrés de 1 à 5
print("Carrés de 1 à 5:", carrés)
# Boucle for avec comprehension imbriquee
pairs = [(x, y) for x in range(1, 4) for y in range(1, 4) if x != y]
print("Paires de nombres differents entre 1 et 3:", pairs)
# Boucle avec break et continue
for i in range(1, 11):
    if i == 5:
        print("On saute le 5.")
        continue  # Passe a l'iteration suivante
    if i == 8:
        print("On arrete la boucle au 8.")
        break  # Sort de la boucle
    print("Iteration", i)
print("Boucle terminee.")
