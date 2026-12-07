ch = input("Donner une chaine : ") 
c = input("Donner un caractère : ") 
C = 0 
for i in ch:    
    if i == c:       
        C = C + 1 
print("Frequence :", C)