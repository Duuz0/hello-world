def calculo_aprovado(notas):
    total = sum(notas)
    media = total / len(notas)
    return media
resultado = calculo_aprovado ([7,8,9])
print(f'Sua média foi{resultado: .2f}')
if resultado > 6:
    print('parabéns, voce passou de ano')
else:
    print('notas baixas, voce reprovou')