patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]

mesures = patient_A + patient_B
print(mesures)

print(sum(mesures) / len(mesures))

print(max(mesures))

print(min(mesures))

for x in mesures:
    if x > 37.5:
        print(x)

print(sorted(mesures))