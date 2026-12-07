temperatures = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]

print(temperatures)

print(temperatures[0])
print(temperatures[-1])

print(temperatures[2])

temperatures.append(37.2)

temperatures[1] = 37.0

temperatures.remove(38.2)

print(len(temperatures))

print(sum(temperatures) / len(temperatures))

print(max(temperatures))
print(min(temperatures))

for t in temperatures:
    if t > 37.5:
        print(t)