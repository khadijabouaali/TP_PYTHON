rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""

print(rapport)

print("Nombre de caractères:", len(rapport))

print("Nombre ECG:", rapport.count("ECG"))

print("Normal existe:", "Normal" in rapport)

nouveau_rapport = rapport.replace("Normal", "À vérifier")
print(nouveau_rapport)

lignes = rapport.splitlines()
print(lignes)