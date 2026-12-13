constantes = {
    "temperature": 37.2,
    "frequence_cardiaque": 78,
    "frequence_respiratoire": 16,
    "saturation_oxygene": 98
}

print(constantes)

print(constantes["temperature"])

constantes["frequence_cardiaque"] = 82

constantes["pression_arterielle"] = "120/80"

for cle, valeur in constantes.items():
    print(cle, ":", valeur)

moyenne = sum(v for v in constantes.values()
              if isinstance(v, (int, float))) / 4

print("Moyenne:", moyenne)

liste = list(constantes.keys())
print(liste)