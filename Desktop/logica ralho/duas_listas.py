nomes = ["kauê","david","samuel","kawan","joão"]
itens = ["mochila","caderno","celular","carregador"]

nomes.sort()
itens.sort()

nomes.extend(["Pedro", "Eduardo"])
tamanho_nomes = len(nomes)
tamanho_itens = len(itens)
nomes.pop(6)

# for nome in nomes:
#     print(nome)

# for item in itens:
#     print(iens)

print(f"A lista de nomes tem {tamanho_nomes} nomes, já a lista de itens tem {tamanho_itens} coisas.")

# for indice in lista_nomes:
#     print(indice)

for indice, valor in enumerate(nomes):
    print(indice +1,"=>",valor)
print("-" * 30)

for indice, valor in enumerate(itens):
    print(indice +1,"=>",valor)
print("-" * 30)

