N = int(input("Donner N : ")) 
while N <= 0:   
   N = int(input("Donner un entier positif : "))
S = 0 
for i in range(1, N + 1):   
    S = S + 1/i 
print("La somme est :", S)