resultat = ("ECG001", "Patient A", 78, "Normal")

id, nom, frequence, etat = resultat

print(id)
print(nom)
print(frequence)
print(etat)

id, nom = nom, id

print(id, nom)

nouveau_tuple = (resultat[0], resultat[2], resultat[3])
print(nouveau_tuple)

date = ("13/12/2026",)
tuple_final = nouveau_tuple + date

print(tuple_final)