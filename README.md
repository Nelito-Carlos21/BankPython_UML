# 🏦 Sistema Bancário OO - Python

Este projeto implementa um sistema bancário simples em Python, utilizando Programação Orientada a Objetos.
Ele substitui estruturas de dicionários por classes e objetos, conforme um modelo UML.

## 🚀 Funcionalidades
- Criar clientes e contas
- Realizar depósitos e saques
- Emitir extratos
- Gerenciar múltiplas contas através de uma classe Banco

## 🧱 Arquitetura
- `Cliente` → Representa um cliente com CPF, nome e endereço.
- `Conta` → Classe base para contas, com saldo, número e histórico.
- `ContaCorrente` → Subclasse de Conta com limite de saque.
- `Banco` → Gerencia cadastro de clientes e contas.
- `main.py` → Interface de linha de comando simples para operar o sistema.

## 🛠️ Como Executar
```bash
cd src
python3 main.py
```

## 📚 Requisitos
- Python 3.8+
- Não há dependências externas

## 📜 Licença
MIT License
