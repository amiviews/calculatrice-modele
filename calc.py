# ===============================================================
# Calculatrice d'équipe - Séminaire Git et GitHub
# UNITECH, dimanche 27 décembre 2026 - Exercice 7 du guide
# ===============================================================
#
# Chaque membre de l'équipe programme UNE opération,
# sur SA propre branche :
#
#   Membre 1 : l'addition        -> branche "addition"
#   Membre 2 : la soustraction   -> branche "soustraction"
#   Membre 3 : la multiplication -> branche "multiplication"
#   Membre 4 : la division       -> branche "division"
#
# Étapes pour chaque membre :
#   git switch main
#   git pull
#   git switch -c <nom-de-la-branche>
#   ... modifier SON bloc ci-dessous, puis tester : python calc.py
#   git add calc.py
#   git commit -m "Programmer l'addition"   (ou votre opération)
#   git push -u origin <nom-de-la-branche>
#   ... puis ouvrir une pull request sur GitHub.
#
# Ne modifiez QUE votre bloc, pour éviter les conflits.
# ===============================================================

# Ligne utilisée pour l'exercice de conflit (module 5) :
# deux membres la modifient en même temps, puis règlent le conflit ensemble.
titre = "Calculatrice de l'équipe"

print("==============================")
print(titre)
print("==============================")
print("1. Addition")
print("2. Soustraction")
print("3. Multiplication")
print("4. Division")

choix = input("Votre choix (1, 2, 3 ou 4) : ")
a = float(input("Premier nombre : "))
b = float(input("Deuxième nombre : "))


if choix == "1":
    # -----------------------------------------------------------
    # Membre 1 : l'addition
    # Remplacez la ligne print ci-dessous par le calcul de a + b
    # et affichez le résultat.
    # -----------------------------------------------------------
    print("Addition : pas encore programmée.")


elif choix == "2":
    # -----------------------------------------------------------
    # Membre 2 : la soustraction
    # Remplacez la ligne print ci-dessous par le calcul de a - b
    # et affichez le résultat.
    # -----------------------------------------------------------
    print("Soustraction : pas encore programmée.")


elif choix == "3":
    # -----------------------------------------------------------
    # Membre 3 : la multiplication
    # Remplacez la ligne print ci-dessous par le calcul de a * b
    # et affichez le résultat.
    # -----------------------------------------------------------
    print("Multiplication : pas encore programmée.")


elif choix == "4":
    # -----------------------------------------------------------
    # Membre 4 : la division
    # Remplacez la ligne print ci-dessous par le calcul de a / b
    # et affichez le résultat.
    # Attention : si b vaut 0, affichez un message d'erreur
    # au lieu de faire le calcul (utilisez un if).
    # -----------------------------------------------------------
    print("Division : pas encore programmée.")


else:
    print("Choix invalide : tapez 1, 2, 3 ou 4.")
