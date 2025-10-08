class Cliente:
    def __init__(self, nome: str, cpf: str, endereco: str):
        self.nome = nome
        self.cpf = cpf
        self.endereco = endereco
        self.contas = []

    def adicionar_conta(self, conta):
        self.contas.append(conta)

    def __str__(self):
        return f"{self.nome} (CPF: {self.cpf})"
