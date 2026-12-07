N = int(input("Donner N : "))

for n in range(1, N + 1):
    temp = n
    s = 0
    nb = len(str(n))

    while temp > 0:
        chiffre = temp % 10
        s = s + chiffre ** nb
        temp = temp // 10

    if s == n:
        print(n)