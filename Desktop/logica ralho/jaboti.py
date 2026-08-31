a = float(input(f'insira um valor: '))
b = float(input(f'insira um valor: '))
def calculo(a,b):
    soma= a+b 
    subtracao= a-b
    divisao= a/b
    multiplicacao= a*b 
    return soma, subtracao, divisao, multiplicacao 
resposta = calculo(10,10)
print(resposta)
 