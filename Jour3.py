# -*- coding: utf-8 -*-


# JOUR 3 : Input et conditions

# Exercice 1 : Saisie simple
# Demandez à l’utilisateur de saisir son prénom et affichez "Bonjour <prénom> !".



# Exercice 2 : Conditions simples
# Demandez l’âge de l’utilisateur et affichez :
# "Vous êtes majeur." si âge >= 18
# "Vous êtes mineur." sinon.




# Exercice 3 : Conditions multiples
# Demandez à l’utilisateur une note sur 20.
# Affichez selon les règles de notation (Très bien, Bien, etc.).




# Exercice 4 : Positif ou négatif
# Demandez un nombre et affichez s’il est positif, négatif ou nul.







# Exercice 5 : Pair ou impair
# Demandez un nombre et affichez s’il est pair ou impair.




# Exercice 6 : Programme avec elif
# Demandez un nombre et dites s’il est inférieur à 10, égal à 10 ou supérieur à 10.




# Exercice 7 : Mini-défi
#   1.	Demande à l’utilisateur son prénom et souhaite-lui la bienvenue.

#	2.	Demande son âge :
#	   •	S’il a moins de 18 ans → affiche “Désolé, vous devez être majeur pour utiliser ce service.” et le programme s’arrête.
#	   •	Sinon → continue.

#	3.	Demande son solde de départ.

#	4.	Propose un menu unique :
#          Que voulez-vous faire ?
#            1 - Vérifier mon solde
#            2 - Déposer de l'argent
#            3 - Retirer de l'argent
#            4 - Quitter

#    5. En foction des choix que vous faites :
#     Si choix 1
#	    affiche le solde.
#	  Sinon Si choix 2 
#       demande combien déposer et met à jour le solde.
#     Sinon Si choix 3 
#	    demande combien retirer. Si le montant est trop grand → affiche “Solde insuffisant”. Sinon met à jour le solde.
#	  Sinon Si choix 4  
#       affiche “Merci et à bientôt !”.
#	  Autre → affiche “Choix invalide”.


# Résolution Défi : Mini-guichet automatique

# 1. Prénom et bienvenue
prenom = input("Entrez votre prénom : ")
print(f"Bonjour {prenom}, bienvenue à la Banque Python !")

# 2. Vérification de l'âge
age = int(input("Entrez votre âge : "))
if age < 18:
    print("Désolé, vous devez être majeur pour utiliser ce service.")
else:
    # 3. Solde de départ
    solde = float(input("Entrez votre solde de départ : "))

    # 4. Menu (une seule fois)
    print("\nQue voulez-vous faire ?")
    print("1 - Vérifier mon solde")
    print("2 - Déposer de l'argent")
    print("3 - Retirer de l'argent")
    print("4 - Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        print(f"Votre solde est de {solde} F.")

    elif choix == "2":
        montant = float(input("Entrez le montant à déposer : "))
        solde += montant
        print(f"Vous avez déposé {montant} €. Nouveau solde : {solde} F.")

    elif choix == "3":
        montant = float(input("Entrez le montant à retirer : "))
        if montant > solde:
            print("Solde insuffisant")
        else:
            solde -= montant
            print(f"Vous avez retiré {montant} €. Nouveau solde : {solde} F.")

    elif choix == "4":
        print("Merci et à bientôt !")

    else:
        print("Choix invalide")
        
        
        