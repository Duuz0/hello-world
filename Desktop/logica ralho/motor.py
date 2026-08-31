# tratando a idade

while True:
    idade = input('digite sua idade: ')
    try:
        idade1 = float(idade)
        break
    except ValueError:
        print('Digite uma número na idade')

if idade1 < 18:
    print("vc precisa ter mais de 18 anos")
    exit()
else:
    print("ok esta é o primeiro requisito")    

#tratando o exame médico

exame_medico = input("Você tem aprovado seu exame médico (sim/não)")

if exame_medico != "sim":
    print("Você precisa ter um exame aprovado: ")
else:
    print("Parabéns vc tem direito")