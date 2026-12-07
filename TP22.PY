ch = input("Donner une chaine : ")
ch = ch.replace(" ", "").lower() 
inv = "" 
for i in ch:    
    inv = i + inv 
if ch == inv:    
    print("Palindrome") 
else:    
    print("Non palindrome")