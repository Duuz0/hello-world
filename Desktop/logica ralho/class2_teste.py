class Carro:
    def __init__(self,nome,modelo,marca,ano,cor):
        self.modelo = modelo
        self.marca = marca
        self.ano = ano
        self.cor = cor
    
    def tabela_fip (self):
        print(f'n\O(a) {self.nome} é do ano {self.ano}!!!, seu modelo é {self.modelo} da marca {self.marca}')

    def comprar(self):
        print(f'O seu carro da marca {self.marca}, do ano {self.ano}, modelo {self.modelo} foi comprado com sucesso')

    def indisponibilização(self):
        print(f'o carro do modelo {self.modelo}, no ano {self.ano}, não está mais disponivel')

    bmw = {
    "e39": {
        "modelo": "540i",
        "ano": 2002,
        "cor": "preto",
        "marca": "bmw",
        "disponibilidade": "disponivel",
    }}

c = Carro(self)
bmw = c(preto {self.cor}, 1991 {self.ano}, bmw {self.marca}, 540i {self.modelo})
mitsubishi = c("lancer")
dodge = c("viper")
