phrase = input("Saisir une phrase : ")

print("Majuscules:", phrase.upper())

print("Minuscules:", phrase.lower())

print("Nombre de caractères:", len(phrase))

mots = phrase.split()

print("Nombre de mots:", len(mots))

voyelles = "aeiouyAEIOUY"
nombre = 0

for lettre in phrase:
    if lettre in voyelles:
        nombre += 1

print("Nombre de voyelles:", nombre)

print("Les mots séparément:")

for mot in mots:
    print(mot)

mot_long = max(mots, key=len)

print("Mot le plus long:", mot_long)