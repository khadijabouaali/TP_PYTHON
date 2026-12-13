appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)

print(appareil_1 == appareil_2)

appareil_3 = appareil_1 + appareil_2
print(appareil_3)

print("Appareil 1:", appareil_1)
print("Appareil 2:", appareil_2)

moyenne_1 = sum(appareil_1) / len(appareil_1)
moyenne_2 = sum(appareil_2) / len(appareil_2)

print("Moyenne 1:", moyenne_1)
print("Moyenne 2:", moyenne_2)

if moyenne_1 > moyenne_2:
    print("Appareil 1")
else:
    print("Appareil 2")