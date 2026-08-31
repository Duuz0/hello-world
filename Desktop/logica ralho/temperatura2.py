T = float(input("Qual a temperatura atual?  "))
V = 0
while T <= 10:
    print(f"A temperatura atual é {T} crítica, procure se agasalhar")
    T = float(input("Está critico, qual a temperatura atual?  "))
    V += 1
    print(f"Alerta ignorado {V} vezes") 
print('acabou o frio')

