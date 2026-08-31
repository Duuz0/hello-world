class Carro:
    def __init__(self,nome,modelo,marca,ano,cor):
        self.nome = nome
        self.modelo = modelo
        self.marca = marca
        self.ano = ano
        self.cor = cor
    
    def tabela_fip (self):
        print(f'\nO(a) carro {self.nome} é do ano {self.ano}, seu modelo é {self.modelo} da marca {self.marca}')

    def comprar(self):
        print(f'\nO seu carro da marca {self.marca}, do ano {self.ano}, modelo {self.modelo} foi comprado com sucesso')

    def indisponibilização(self):
        print(f'\nO carro do modelo {self.modelo}, no ano {self.ano}, não está mais disponivel')

c = Carro
bmw = Carro('e39','540i','bmw','2002','preto')
dodge = Carro('viper','rt-10','dodge','1991','vermelho')

carro_interesse = input('\nQual o carro do seu interesse? (e39/viper) ')

if carro_interesse.lower() == 'e39':
    print(bmw.tabela_fip())
    carro_comprar = input('\nVocê tem interesse em comprar? (sim/não) ')
    if carro_comprar.lower() == 'sim':
        print(bmw.comprar())
    elif carro_comprar.lower() == 'não':
        print('\nObrigado, até a próxima!!!')
    else:
        print('\nResposta não reconhecida. Por favor, responda com "sim" ou "não".')

elif carro_interesse.lower() == 'viper':
    print(dodge.tabela_fip())
    carro_comprar = input('\nVocê tem interesse em comprar? (sim/não) ')
    if carro_comprar.lower() == 'sim':
        print(dodge.comprar())
    elif carro_comprar.lower() == 'não':
        print('\nObrigado, até a próxima!!!')
    else:
        print('\nResposta não reconhecida. Por favor, responda com "sim" ou "não".')

else:
    print('\nCarro não encontrado.')