# Criando um dicionário para armazenar informações sobre produtos à venda.
# As chaves do dicionário são os nomes dos produtos (strings).
# Os valores são outros dicionários que contêm os detalhes de cada produto.

produtos_em_estoque = {
    "Notebook Dell G15": {
        "id": "NB-DELL-G15",
        "preço": 6500.00,
        "quantidade": 15,
        "categoria": "Eletrônicos",
        "vendido_em": "unidade"
    },
    "Mouse Gamer HyperX": {
        "id": "M-HX-G",
        "preço": 250.50,
        "quantidade": 30,
        "categoria": "Acessórios",
        "vendido_em": "unidade"
    },
    "Monitor LED 27 polegadas": {
        "id": "MON-27-LED",
        "preço": 1200.00,
        "quantidade": 8,
        "categoria": "Eletrônicos",
        "vendido_em": "unidade"
    }
}

# --- Exemplo de como acessar informações no dicionário ---

# Acessando o preço do "Notebook Dell G15"
preco_notebook = produtos_em_estoque["Notebook Dell G15"]["preço"]
print(f"O preço do Notebook Dell G15 é: R${preco_notebook}")



# Acessando a quantidade do "Mouse Gamer HyperX"
quantidade_notebook = produtos_em_estoque["Notebook Dell G15"]["quantidade"]
print(f"Quantidade em estoque do Notebook Dell G15: {quantidade_notebook}")




# --- Exemplo de como adicionar um novo produto ---

produtos_em_estoque["Teclado Mecânico Logitech"] = {
    "id": "T-LOGI-MEC",
    "preço": 450.00,
    "quantidade": 22,
    "categoria": "Acessórios",
    "vendido_em": "unidade"
}


quantidade_teclado = produtos_em_estoque['Teclado Mecânico Logitech']["quantidade"]
print(f"Quantidade em estoque de teclado Mecânico Logitech: {quantidade_monitor}")


print("\n--- Dicionário atualizado com um novo produto ---")
print(produtos_em_estoque)



'''
# simulando uma venda

# 1. Checa se o produto existe no dicionário
if "Monitor LED 27 polegadas" not in produtos_em_estoque:
    print(f"Erro: Produto '{"Monitor LED 27 polegadas"}' não encontrado no estoque.")
else:
   print(f'A quantidade de quantidade_Monitor LED 27 polegadas em estque é {quantidade_monitor}')     



# --- Exemplo de como atualizar a quantidade de um produto após uma venda ---

# Supondo que 1 unidade do monitor foi vendida
produtos_em_estoque["Monitor LED 27 polegadas"]["quantidade"] -= 1

print("\n--- Dicionário após a venda de um monitor ---")
print(f"Nova quantidade do Monitor LED 27 polegadas: {produtos_em_estoque['Monitor LED 27 polegadas']['quantidade']}")
'''
