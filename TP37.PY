lettre = input("Donner une lettre : ")

if lettre.lower() in "aeiouy":
    print("Voyelle")
else:
    print("Consonne")