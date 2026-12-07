frequences = [72, 75, 80, 78, 85, 90, 76, 82]
print(frequences)
frequences.append(88)
croissant = sorted(frequences)
print(croissant)
decroissant = sorted(frequences, reverse=True)
print(decroissant)
print(frequences.count(80))
print(90 in frequences)
sup_80 = [x for x in frequences if x > 80]
print(sup_80)
print(sum(frequences) / len(frequences))