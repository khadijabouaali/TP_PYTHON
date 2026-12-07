N = int(input("Donner un entier positif : ")) 
S = 0 
temp = N 
while temp > 0:    
    chiffre = temp % 10    
    F = 1    
    for i in range(1, chiffre + 1):        
        F = F * i    
    S = S + F    
    temp = temp // 10 
if S == N:    
    print("Nombre fort") 
else:    
    print("Nombre non fort")