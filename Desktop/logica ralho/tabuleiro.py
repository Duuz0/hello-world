import random
matriz = [[" " for _ in range(5)]for _ in range (5)]

for linha in matriz:
    print ("O" .join (linha))
    print ("_"*9)

#escolha aleatoriamente
linha_tesouro = random.randint (0, 2)
coluna_tesouro = random.randint (0, 2)

#tentativas
tentativas = 5

print ("Bem vindo ao caça tesouro")
print ("Você tem 5 tentativas para encontrar o tesouro")


while tentativas > 0:
    print ("\nTabuleiro:")
    for linha in matriz:
        print ("|".join (linha))
        print ("-" *5)
    
    linha = int(input("Escolha a linha (0 a 2): "))
    coluna = int(input("Escolha a coluna (0 a 2): "))

    if linha == linha_tesouro and coluna == coluna_tesouro:
        matriz[linha][coluna] = "Correto!!!"
        print("\nParabéns! Você encontrou o tesouro!")
        break
    else:
        print("nada aqui... tente novamente")
        matriz[linha][coluna] = "X"
        tentativas -= 1 

if tentativas == 0:
    print("\nFim de jogo!!, o tesouro estava em:")
    matriz[linha_tesouro][coluna_tesouro] = "Acertou"

print("\nTabuleiro final: ")
for linha in matriz:
    print("|" .join (linha))
    print ("-" *5)
