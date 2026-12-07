ch = input("Donner une chaine : ")

resultat = ""
compteur = 1

for i in range(len(ch) - 1):
    if ch[i] == ch[i + 1]:
        compteur += 1
    else:
        resultat += ch[i] + str(compteur)
        compteur = 1

if len(ch) > 0:
    resultat += ch[-1] + str(compteur)

print("Résultat :", resultat)