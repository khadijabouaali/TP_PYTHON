maxi = int(input("Donner le premier entier : "))
n = int(input("Donner le deuxième entier : "))

if n > maxi:
    maxi = n

n = int(input("Donner le troisième entier : "))

if n > maxi:
    maxi = n

n = int(input("Donner le quatrième entier : "))

if n > maxi:
    maxi = n

print("Le plus grand est :", maxi)