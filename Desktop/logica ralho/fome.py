fome = input('Você está com fome? ')

if fome == "s":
    comida = input('tem algo pra comer? ')

    if comida == "sim":
        print('Legal, vamos preparar nossa comida!!')
    elif comida == "não":
        print('Vamos ao mercado fazer as compras!!!')
elif fome == "n":
    print('dboa')
else:
    print('resposta inncorreta')
