N = int(input("Donner un entier positif : ")) 
S = 0 
for i in range(1, N):   
    if N % i == 0:       
        S = S + i 
if S == N:   
    print("Nombre parfait") 
else:   
    print("Nombre non parfait")