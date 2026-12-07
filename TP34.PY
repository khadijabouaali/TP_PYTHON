nom1 = input("Nom de la première personne : ")
age1 = int(input("Âge : "))

nom2 = input("Nom de la deuxième personne : ")
age2 = int(input("Âge : "))

nom3 = input("Nom de la troisième personne : ")
age3 = int(input("Âge : "))

if age1 >= age2 and age1 >= age3:
    print("La personne la plus âgée est :", nom1)
elif age2 >= age1 and age2 >= age3:
    print("La personne la plus âgée est :", nom2)
else:
    print("La personne la plus âgée est :", nom3)