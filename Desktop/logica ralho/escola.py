while True:
    print('responda somente com s ou n')
    mes = input("Estamos em Dezembro? ")

    if mes == "s":
        nota = input("fechamos tudo? ")
        if nota == "s":
            obrigacao = input("Temos alguma outra obrigação? ")
            if obrigacao == "n":
                print("Partiu férias!!!")
            if obrigacao == "s":
                print("Termine as obrigacoes!!!")    
        if nota == "n":
            print("Estude!!!")
    if mes == "n":
        print("Estude!!!")