from cliente import Cliente
from conta import ContaCorrente

class Banco:
    def __init__(self):
        self.clientes = []
        self.contas = []

    def criar_cliente(self, nome, cpf, endereco):
        # evita duplicar CPF
        existing = next((c for c in self.clientes if c.cpf == cpf), None)
        if existing:
            print(f"⚠️ Cliente com CPF {cpf} já existe: {existing.nome}")
            return existing

        cliente = Cliente(nome, cpf, endereco)
        self.clientes.append(cliente)
        print(f"👤 Cliente {nome} criado com sucesso.")
        return cliente

    def criar_conta_corrente(self, cliente):
        conta = ContaCorrente(cliente)
        cliente.adicionar_conta(conta)
        self.contas.append(conta)
        print(f"🏦 Conta Corrente {conta.numero} criada para {cliente.nome}.")
        return conta

    def listar_clientes(self):
        print("\n👥 Lista de Clientes:")
        for c in self.clientes:
            print(f"- {c}")

    def listar_contas(self):
        print("\n🏦 Lista de Contas:")
        for conta in self.contas:
            print(f"Conta {conta.numero} - Cliente: {conta.cliente.nome} - Saldo: R$ {conta.saldo:.2f}")
