from datetime import datetime

class Conta:
    _numero_conta = 1

    def __init__(self, cliente):
        self.numero = Conta._numero_conta
        Conta._numero_conta += 1

        self.cliente = cliente
        self.saldo = 0.0
        self.historico = []

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.historico.append(f"{datetime.now()} - Depósito: R$ {valor:.2f}")
            print(f"✅ Depósito de R$ {valor:.2f} realizado com sucesso.")
        else:
            print("❌ Valor de depósito inválido.")

    def sacar(self, valor):
        if 0 < valor <= self.saldo:
            self.saldo -= valor
            self.historico.append(f"{datetime.now()} - Saque: R$ {valor:.2f}")
            print(f"✅ Saque de R$ {valor:.2f} realizado com sucesso.")
        else:
            print("❌ Saldo insuficiente ou valor inválido.")

    def extrato(self):
        print(f"\n📄 Extrato da conta {self.numero}")
        for item in self.historico:
            print(item)
        print(f"Saldo atual: R$ {self.saldo:.2f}\n")


class ContaCorrente(Conta):
    def __init__(self, cliente, limite=500):
        super().__init__(cliente)
        self.limite = limite

    def sacar(self, valor):
        if 0 < valor <= self.saldo + self.limite:
            # allow overdraft up to limite
            self.saldo -= valor
            self.historico.append(f"{datetime.now()} - Saque CC: R$ {valor:.2f}")
            print(f"✅ Saque de R$ {valor:.2f} realizado (Conta Corrente).")
        else:
            print("❌ Limite insuficiente para saque.")
