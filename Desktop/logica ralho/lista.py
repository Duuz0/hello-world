cp = [10, 20, 30, 40, 50, 1000, 70, 80, 90, 100]

tamanho = len(cp)
maximo = max(cp)  # chama a função max corretamente

print(f"os contatos são {tamanho}")
print(cp[6])  # imprime o elemento no índice 6 (que é 70)

cp.append(1000)  # adiciona 1000 no final da lista
cp.append(1000)  # adiciona mais um 1000 no final da lista
print(cp)

igual = cp.count(1000)  # conta quantas vezes 1000 aparece na lista
print(igual)

cp.insert(6, 1000)  # insere 1000 no índice 6
print(cp)  # imprime a lista atualizada

cp.remove(1000)  # remove a primeira ocorrência de 1000 na lista

soma = sum(cp)  # soma todos os elementos da lista
print(soma)

media = soma / len(cp)  # calcula a média dos valores na lista
print(media)
