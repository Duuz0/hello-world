Al1 = float(input("Qual a nota do aluno 1?  "))
Al2 = float(input("Qual a nota do aluno 2?  "))
Al3 = float(input("Qual a nota do aluno 3?  "))
Al4 = float(input("Qual a nota do aluno 4?  "))

#aprovado ou reprovado
if Al1 <= 5:
    print("Estuda nojento 1")
if Al2 <= 5:
    print("Estuda nojento 2")
if Al3 <= 5:
    print("Estuda nojento 3")
if Al4 <= 5:
    print("Estuda nojento 4")

#somatória de notas
media = Al1 + Al2 + Al3 + Al4 
print(f"As notas totais foram: {media}")

qtdnota = media/4
print(f"A média da sala é {qtdnota}")
