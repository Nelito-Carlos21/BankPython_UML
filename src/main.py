from banco import Banco

def menu():
    print("""
    === Sistema Bancário OO ===
    [1] Criar cliente
    [2] Criar conta corrente
    [3] Depositar
    [4] Sacar
    [5] Extrato
    [6] Listar clientes
    [7] Listar contas
    [0] Sair
    """)

banco = Banco()

def encontrar_conta_por_numero(num):
    return next((c for c in banco.contas if c.numero == num), None)

while True:
    menu()
    opc = input("Escolha: ").strip()

    if opc == "1":
        nome = input("Nome: ")
        cpf = input("CPF: ")
        end = input("Endereço: ")
        banco.criar_cliente(nome, cpf, end)

    elif opc == "2":
        cpf = input("CPF do cliente: ")
        cliente = next((c for c in banco.clientes if c.cpf == cpf), None)
        if cliente:
            banco.criar_conta_corrente(cliente)
        else:
            print("❌ Cliente não encontrado.")

    elif opc == "3":
        try:
            num = int(input("Número da conta: "))
            valor = float(input("Valor: "))
        except ValueError:
            print("❌ Entrada inválida.")
            continue
        conta = encontrar_conta_por_numero(num)
        if conta:
            conta.depositar(valor)
        else:
            print("❌ Conta não encontrada.")

    elif opc == "4":
        try:
            num = int(input("Número da conta: "))
            valor = float(input("Valor: "))
        except ValueError:
            print("❌ Entrada inválida.")
            continue
        conta = encontrar_conta_por_numero(num)
        if conta:
            conta.sacar(valor)
        else:
            print("❌ Conta não encontrada.")

    elif opc == "5":
        try:
            num = int(input("Número da conta: "))
        except ValueError:
            print("❌ Entrada inválida.")
            continue
        conta = encontrar_conta_por_numero(num)
        if conta:
            conta.extrato()
        else:
            print("❌ Conta não encontrada.")

    elif opc == "6":
        banco.listar_clientes()

    elif opc == "7":
        banco.listar_contas()

    elif opc == "0":
        print("👋 Saindo...")
        break

    else:
        print("❌ Opção inválida.")
