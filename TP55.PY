groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}

print("Compétences communes:", groupe_A.intersection(groupe_B))

print("Propres à A:", groupe_A.difference(groupe_B))

print("Propres à B:", groupe_B.difference(groupe_A))

print("Toutes les compétences:", groupe_A.union(groupe_B))

print("A possède toutes les compétences de B:",
      groupe_A.issuperset(groupe_B))