chaine = "PYTHONIQUE"
motif = "THON"

trouve = False

for i in range(len(chaine) - len(motif) + 1):
    j = 0

    while j < len(motif) and chaine[i + j] == motif[j]:
        j += 1

    if j == len(motif):
        trouve = True
        print("Mot trouvé à la position :", i)
        break

if not trouve:
    print("Mot non trouvé")