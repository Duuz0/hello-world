notas = [[0,0,0,0,0],
         [1,2,3,4,5],
         [1,2,3,4,5],
         [1,2,3,4,5]
        ]

cont = soma = 0

for i in range(len(notas)):
    print(i)

    for i2 in range(len(notas[i])):
        soma += notas [i][i2]
        cont += 1
media = soma/cont
print(media)