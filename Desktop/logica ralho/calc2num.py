n1 = float(input('Digite o seu primeiro num:'))
n2 = float(input('digite o segundo num:'))
op = input('digite o operador(+, -, *, /):')

soma = (n1+n2)
subtração = (n1-n2)
multiplicação = (n1*n2)
divisão = (n1/n2)

if op == "+":
    print(f'o valor da soma é: {soma}')
elif op == "-":
    print(f'o valor da subtração é: {subtração}')
elif op == "*":
    print(f'o valor da multiplicação é: {multiplicação}')
elif op == "/":
    print(f'o valor da divisão é: {divisão}')
else:
    print('n deu') 