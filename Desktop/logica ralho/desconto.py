V = float (input ("insira o valor da sua compra: "))

if V > 499:
    print('Você possui um desconto de 10% na sua compra final')
elif V > 199:
        print('Você possui um desconto de 5% na sua compra final')
elif V > 99:
         print('Não há descontos disponíveis para sua compra')
elif V <= 99:
       print('Será adicionado uma taxa de frete a sua compra')

else:
      "fim"