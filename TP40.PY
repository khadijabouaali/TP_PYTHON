n = int(input("Donner un nombre positif : "))
s = 0

for i in range(1, n):
    if n % i == 0:
        s = s + i

if s == n:
    print(n, "est un nombre parfait")
else:
    print(n, "n'est pas un nombre parfait")