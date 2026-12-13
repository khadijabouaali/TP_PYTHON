patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}
}

print(patients)

print(patients["P002"]["nom"])

print(patients["P003"]["temperature"])

patients["P004"] = {
    "nom": "Amine",
    "age": 22,
    "temperature": 37.0
}

patients["P001"]["age"] = 26

somme = 0

for p in patients.values():
    somme += p["temperature"]

moyenne = somme / len(patients)

print("Moyenne:", moyenne)

for id, p in patients.items():
    if p["temperature"] > 37.0:
        print(id, p)

print("Nombre total:", len(patients))