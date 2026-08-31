interesse = input("Qual é o seu interesse principal? (tecnologia/artes/ciências): ").lower()
experiencia = input("Qual é o seu nível de experiência? (iniciante/intermediario/avancado): ").lower()


if interesse == "tecnologia":
    if experiencia == "iniciante":
        print: ("Introdução à programação")
    elif experiencia == "intermediario":
        print:("Desenvolvimento Web")
    else:
        print:("Inteligência Artificial avançada")
elif interesse == "artes":
    if experiencia == "iniciante":
        print:("Fundamentos do desenho")
    elif experiencia == "intermediario":
        print:("Técnicas de pintura")
    else:
        print:("História da Arte Moderna")
else:  # ciências
    if experiencia == "iniciante":
        print:("Ciências para todos")
    elif experiencia == "intermediario":
        print:("Química experimental")
    else:
        print:("Física teórica")