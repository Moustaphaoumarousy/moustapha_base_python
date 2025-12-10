# Programmation Oriente Objet
class Dog:
    species = "Canis familiaris"  # Attribut de classe
    
    def __init__(self, name, age):
        """Constructeur de la classe Dog."""
        self.name = name  # Attribut d'instance
        self.age = age    # Attribut d'instance
        
Dog1 = Dog("Buddy", 3)
Dog2 = Dog("Lucy", 5)
print(f"{Dog1.name} est un {Dog1.species} et a {Dog1.age} ans.")
print(f"{Dog2.name} est un {Dog2.species} et a {Dog2.age} ans.")

# Acceder a une instance
print(Dog1.name)  # Affiche "Buddy"
print(Dog2.age)   # Affiche 5
# Modifier un attribut d'instance
Dog1.age = 4
print(f"{Dog1.name} a maintenant {Dog1.age} ans.")

# Ajouter un nouvel attribut d'instance
Dog1.breed = "Golden Retriever"
print(f"{Dog1.name} est un {Dog1.breed}.")

# Supprimer un attribut d'instance
del Dog2.age

# Verifier l'existence d'un attribut avec hasattr
# hasattr est une fonction integree qui retourne True si l'objet a l'attribut specifie, sinon False
print(hasattr(Dog1, 'breed'))  # Affiche True
print(hasattr(Dog2, 'age'))  # Affiche False

# Supprimer un attribut de classe
del Dog.species # Supprime l'attribut de classe species pour toutes les instances
print(hasattr(Dog1, 'species'))  # Affiche False    
print(hasattr(Dog2, 'species'))  # Affiche False
# Verifier l'existence d'un attribut de classe
print(hasattr(Dog, 'species'))  # Affiche False

# differance entre attributs de classe et d'instance
# Les attributs de classe sont partages par toutes les instances de la classe
# Les attributs d'instance sont specifiques a chaque instance
class Cat:
    species = "Felis catus"  # Attribut de classe
    
    def __init__(self, name, age):
        """Constructeur de la classe Cat."""
        self.name = name  # Attribut d'instance
        self.age = age    # Attribut d'instance
        
Cat1 = Cat("Whiskers", 2)
Cat2 = Cat("Mittens", 4)
print(f"{Cat1.name} est un {Cat1.species} et a {Cat1.age} ans.")
print(f"{Cat2.name} est un {Cat2.species} et a {Cat2.age} ans.")

# Modifier l'attribut de classe
Cat.species = "Felis silvestris catus" # Modifie l'attribut de classe pour toutes les instances
print(f"{Cat1.name} est un {Cat1.species}.")
print(f"{Cat2.name} est un {Cat2.species}.")

# Notion de d'heritage (heredite)
# Une classe peut heriter des attributs et methodes d'une autre classe
# La classe parente est appelee superclasse et la classe enfant est appelee sous-classe 
class Animal:
    def __init__(self, name):
        self.name = name
        
    def speak(self):
        raise NotImplementedError("Subclasses must implement this method")

class Dog(Animal):
    def speak(self):
        return "Woof!"
class Cat(Animal):
    def speak(self):
        return "Meow!"
dog = Dog("Buddy")
cat = Cat("Whiskers")
print(f"{dog.name} dit {dog.speak()}")
print(f"{cat.name} dit {cat.speak()}")

# Heritage simple et multiple
# Heritage simple: une sous-classe herite d'une seule superclasse
# Heritage multiple: une sous-classe herite de plusieurs superclasses
class A:
    def method_a(self):
        return "Method from class A"
class B:
    def method_b(self):
        return "Method from class B"
    
class C(A, B):  # Heritage multiple
    def method_c(self):
        return "Method from class C"
c = C()
print(c.method_a())  # Appel de la methode de la classe A
print(c.method_b())  # Appel de la methode de la classe B
print(c.method_c())  # Appel de la methode de la classe C
# Utilisation de super() pour appeler des methodes de la superclasse
class Parent:
    def __init__(self, name):
        self.name = name
        
    def greet(self):
        return f"Hello, I am {self.name} from Parent class."
class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # Appel du constructeur de la superclasse
        self.age = age
        
    def greet(self):
        parent_greet = super().greet()  # Appel de la methode de la superclasse
        return f"{parent_greet} I am {self.age} years old from Child class."
child = Child("Alice", 10)
print(child.greet())

# Les methodes magiques (dunder methods)
# Les methodes magiques sont des methodes speciales qui commencent et se terminent par
# deux underscores (__) et permettent de definir le comportement des objets
# Exemple: __init__, __str__, __repr__, __add__, __len__, etc.
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def __str__(self):
        return f"Point({self.x}, {self.y})"
    
    def __add__(self, other):
        if isinstance(other, Point):
            return Point(self.x + other.x, self.y + other.y)
        return NotImplemented
    
    def __len__(self):
        return int((self.x**2 + self.y**2)**0.5)  # Longueur du vecteur (distance a l'origine)
p1 = Point(2, 3)
p2 = Point(4, 5)
print(p1)  # Appel de __str__
print(p2)  # Appel de __str__
p3 = p1 + p2  # Appel de __add__
print(p3)  # Affiche Point(6, 8)
print("Longueur de p3:", len(p3))  # Appel de __len__

# Les proprietes (getters et setters)
# Les proprietes permettent de gerer l'acces aux attributs d'une classe
# Elles sont definies avec le decorateur @property
class Rectangle:
    def __init__(self, width, height):
        self._width = width  # Attribut prive
        self._height = height  # Attribut prive
        
    @property
    def width(self):
        return self._width
    
    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError("Width must be positive")
        self._width = value
        
    @property
    def height(self):
        return self._height
    
    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError("Height must be positive")
        self._height = value
        
    @property
    def area(self):
        return self._width * self._height  # Propriete calculee (sans setter)   
rect = Rectangle(4, 5)
print("Width:", rect.width)  # Appel du getter
print("Height:", rect.height)  # Appel du getter
print("Area:", rect.area)  # Appel du getter pour la propriete calcule
rect.width = 6  # Appel du setter
rect.height = 7  # Appel du setter
print("New Area:", rect.area)  # Affiche la nouvelle aire
# rect.width = -3  # Provoque une ValueError
# rect.height = 0  # Provoque une ValueError

# Les methodes de classe et statiques
# Les methodes de classe sont definies avec le decorateur @classmethod
# Elles prennent la classe comme premier argument (cls)
# Les methodes statiques sont definies avec le decorateur @staticmethod
# Elles ne prennent ni la classe ni l'instance comme premier argument
class Circle:
    pi = 3.14159  # Attribut de classe
    
    def __init__(self, radius):
        self.radius = radius  # Attribut d'instance
        
    @classmethod
    def from_diameter(cls, diameter):
        """Methode de classe pour creer un cercle a partir du diametre."""
        radius = diameter / 2
        return cls(radius)
    
    @staticmethod
    def area(radius):
        """Methode statique pour calculer l'aire d'un cercle."""
        return Circle.pi * (radius ** 2)
circle1 = Circle(5)
print("Radius:", circle1.radius)
circle2 = Circle.from_diameter(20)  # Appel de la methode de classe
print("Radius from diameter:", circle2.radius)
print("Area using static method:", Circle.area(5))  # Appel de la methode statique
print("Area of circle1:", Circle.area(circle1.radius))  # Aire de circle1
print("Area of circle2:", Circle.area(circle2.radius))  # Aire de circle2

# Les attributs et methodes prives
# En Python, les attributs et methodes prives sont precedes de deux underscores (__
# Cela les rendent difficiles d'acces depuis l'exterieur de la classe
class Secret:
    def __init__(self, secret_value):
        self.__secret_value = secret_value  # Attribut prive
        
    def __reveal_secret(self):  # Methode privee
        return f"The secret value is: {self.__secret_value}"
    
    def public_method(self):
        return self.__reveal_secret()  # Acces a la methode privee depuis une methode publique

# notion de polymorphisme
# Le polymorphisme permet d'utiliser une meme interface pour differentes classes
class Bird:
    def speak(self):
        return "Chirp!"
class Dog:
    def speak(self):
        return "Woof!"
class Cat:
    def speak(self):
        return "Meow!"
def animal_sound(animal):
    """Fonction qui utilise le polymorphisme pour appeler la methode speak."""
    print(animal.speak())
bird = Bird()
dog = Dog() 
cat = Cat()
animal_sound(bird)  # Affiche "Chirp!"
animal_sound(dog)   # Affiche "Woof!"
animal_sound(cat)   # Affiche "Meow!"

# notion d'encapsulation
# L'encapsulation consiste a restreindre l'acces direct aux attributs et methodes
# d'une classe et a fournir des methodes publiques pour y acceder
class BankAccount:
    def __init__(self, initial_balance):
        self.__balance = initial_balance  # Attribut prive
        
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive")
            
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew: {amount}")
        else:
            print("Invalid withdrawal amount")
            
    def get_balance(self):
        return self.__balance  # Methode publique pour acceder au solde 
account = BankAccount(100)
account.deposit(50)  # Depose 50
account.withdraw(30)  # Retire 30
print("Current balance:", account.get_balance())  # Affiche le solde actuel
# account.__balance  # Provoque une erreur d'attribut prive
# account.__reveal_secret()  # Provoque une erreur d'attribut prive


# gestion des erreurs et exceptions
# Les exceptions permettent de gerer les erreurs de maniere elegante et controllee
try:
    x = int(input("Entrez un nombre entier: "))
    y = int(input("Entrez un autre nombre entier: "))
    result = x / y
    print(f"La division de {x} par {y} est {result}")
except ValueError:
    print("Erreur: Veuillez entrer des nombres entiers valides.")
except ZeroDivisionError:
    print("Erreur: Division par zero n'est pas permise.")
except Exception as e:
    print(f"Une erreur inattendue est survenue: {e}")
else:
    print("La division a ete effectuee avec succes.")
finally:
    print("Merci d'utiliser ce programme.")
    
# gestion des erreurs personnalisees
class CustomError(Exception):
    """Classe de base pour les exceptions personnalisees."""
    pass
class NegativeValueError(CustomError):
    """Exception levee pour les valeurs negatives."""
    pass
def check_positive(value):
    """Verifie si la valeur est positive."""
    if value < 0:
        raise NegativeValueError("La valeur ne doit pas etre negative.")
    return True
try:
    num = float(input("Entrez un nombre positif: "))
    check_positive(num)
    print(f"Vous avez entre: {num}")
except NegativeValueError as ne:
    print(f"Erreur: {ne}")
except ValueError:
    print("Erreur: Veuillez entrer un nombre valide.")
except Exception as e:
    print(f"Une erreur inattendue est survenue: {e}")
else:
    print("Le nombre est positif.")
    
