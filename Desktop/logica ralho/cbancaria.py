class ContaBancaria:
    def __init__(self, nome, debito, credito, cpf):
        self.nome = nome
        self.debito = debito
        self.credito = credito
        self.cpf = cpf
        self.transacoes = []

    def depositar(self, valor):
        self.debito += valor
        self.registro_transacoes("deposito", valor)

    def registro_transacoes(self, tipo, valor):
        self.transacoes.append({"tipo": tipo, "valor": valor})

    def consultar_saldo(self):
        print(f"\nO saldo da conta de {self.nome} é R${self.debito:.2f}")

Eduardo = ContaBancaria("Eduardo", 0, 100, 987654)

Eduardo.depositar(1279)

Eduardo.consultar_saldo()
