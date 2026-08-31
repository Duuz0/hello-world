celular = input('O celular está co bateria? (sim,não) : ')

if celular == "sim":
    jbl = input('A JBL está carregada? : ')
    
    if jbl == "sim":
        n3 = input('o seu quarto tem som acustico? (sim,não) : ')

        if n3 == 'sim' :
            print(f'som na caixa pai!!!')

        elif n3 == 'não' :
            horario = float(input('Que horas são? : '))
            if horario <=22:
                print(' ----------------- ')
                print('som na caixa pai!!!')
                print(' ----------------- ')
            elif horario >=22:
                print('pode não man')
else:
    print('Não pode')
