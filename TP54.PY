ID = ["EQ001", "EQ002", "EQ003", "EQ002",
      "EQ004", "EQ001", "EQ005", "EQ003"]

ensemble = set(ID)

print("Identifiants uniques:", ensemble)
print("Nombre unique:", len(ensemble))
print("Nombre liste:", len(ID))
print("Nombre ensemble:", len(ensemble))

for x in ID:
    if ID.count(x) > 1:
        print(x)