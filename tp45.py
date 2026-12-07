n = int(input("Donner un nombre positif : "))

temp = n
s = 0
nb = len(str(n))

while temp > 0:
    chiffre = temp % 10
    s = s + chiffre ** nb
    temp = temp // 10

if s == n:
    print(n, "est un nombre d'Armstrong")
else:
    print(n, "n'est pas un nombre d'Armstrong")