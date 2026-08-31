import time as tm

while True:
    n= input('quanto tempo para a explosão?: ')
    try:
        numero1=int(n)
        if numero1 < 0:
            print('entre com um numero positivo')
            continue
        break

    except ValueError:
     print('entre com um numero válido')

n1=numero1%2
def contagem_regressiva(tempo):
    for n1 in range(tempo,0,-1):
        print(n1)
        tm.sleep(1)
        print('acaba em: ')
contagem_regressiva(n)

while True:
    if n1==0:
        print('Par')
    else:
        print('Impar')
    tm.sleep(4)
    break