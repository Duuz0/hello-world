senha_correta = "123" 
tentativas = " "
tentativas_restantes =3
senha = input ("Digite sua senha: ")
if senha == senha_correta:
    print ("senha correta")
else:
    print ("senha incorreta")
    while senha_correta != tentativas and tentativas_restantes >0:
        tentativas = input (f"entre com sua senha. voce ainda tem {tentativas_restantes}: ")
        tentativas_restantes -=1
    if tentativas == senha_correta:
        if tentativas_restantes >0:
            print ("senha incorreta")
    else:
            print ("maximo de tentativas")
    if tentativas == senha_correta:
        print ("senha ok")