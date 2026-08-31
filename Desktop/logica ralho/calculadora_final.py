#primeiro n
while True:
    n1 = input("Digite n1= ")
    try:
        decimal1 = float (n1)
        break
    except ValueError:
        print("caracter invalido, entre com outro número")
#segundo n
while True:
    n2 = input("Digite n2= ")
    try:
        decimal2 = float (n2)
        break
    except ValueError:
        print("Você digitou os seguintes números")
        print(f"numero 1 = {decimal1}")
        print(f"numero 2 = {decimal2}")

#tratar operações
#escolha operações 
while True:
    operacao = input("\nDigite operação desejada (+, -, *,/)= ")
    if operacao in ('+','-','*','/'):
        break
    else:
        print("operação inválida")
#soma

if operacao == '+':
    conta = (decimal1 + decimal2)
    print("\nO valor da soma é {}".format(conta))
    print("Parabéns, conta finalizada")

#subtração
if operacao == '-':
        conta = (decimal1 - decimal2)
        print(f"\nO valor da subtração é {conta}")
        print("Parabéns, conta finalizada")

#multiplicação
if operacao == '*':
        conta = (decimal1*decimal2)
        print(f"nO valor da multipicação é {conta}")
        print("Parabéns, conta finalizada")

#divisão
if operacao == '/' and decimal2 != 0:
        print("\nO valor é " + " " + str(decimal1/decimal2))
        print("Parabéns, conta finalizada")
