presentes = [
    ["faca", "tramontina"],
    ["panela","depressão"],
    ["celular", "xiaomi"]]

print(presentes[1])

presentes[0].append('garfo')

# for i in presentes:
#     print(i)

print((presentes[0][2]))

for i, valor in enumerate(presentes):
    print()
    print('=>', valor)
    print()

print(presentes.count('celular'))