import textwrap

def menu():

    menu = """

    [d]\tDepositar
    [s]\tSacar
    [e]\tExtrato
    [nc]\tNova Conta
    [nu]\tNovo usuário
    [lc]\tListar contas
    [q]\tSair

    => """
    return input(textwrap.dedent(menu))

def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print(f"\nSaldo total: R${saldo:.2f}")
        print("\n=== Depósito realizado com sucesso! ===")
    else:
        print("Depósito inválido")

    return saldo, extrato

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):

    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:  
        print("FALHA NA OPERAÇÃO! O valor presente na sua conta não é suficiente")

    elif excedeu_limite:
        print("FALHA NA OPERAÇÃO! O valor do seu saque excede o limite")

    elif excedeu_saques:
        print("FALHA NA OPERAÇÃO! Seu limite de saques foi atingido, tente novamente em um período de 24h")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R${valor:.2f}\n"
        numero_saques += 1 
        print(f"\nSaldo total: R${saldo:.2f}")
        print("\n=== Saque realizado com sucesso! ===")

    else:
        print("FALHA NA OPERAÇÃO! valor inválido")

    return saldo, extrato

def exibirExtrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def criarUsuario(usuarios):
    cpf = input("Informe seu CPF (APENAS números):")

    if len(cpf) != 11 or not cpf.isdigit():
        print("CPF inválido!\nVerifique se inseriu os 11 números corretamente.")
        return
    
    usuario = filtrarUsuario(cpf, usuarios)

    if usuario:
        print("Usuário existente")
        return
    
    nome = input("Insira seu nome: ")
    data_nasci = input("Sua data de nascimento no formado (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ")

    usuarios.append({"nome":nome, "data_nascimento":data_nasci, "cpf":cpf, "endereco":endereco})
    print("=== Usuário criado com sucesso! ===")

def filtrarUsuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None

def criarConta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF: ")
    usuarios = filtrarUsuario(cpf, usuarios)

    if usuarios:
        print("\n=== Conta criada com sucesso! ===")
        return{"agencia":agencia, "numero_conta":numero_conta, "usuarios":usuarios}
    
    print("Usuário não encontrado")


def listar_contas(contas):
    for conta in contas:
        linha = f"""\
            Agência:\t{conta['agencia']}
            C/C:\t\t{conta['numero_conta']}
            Titular:\t{conta['usuarios']['nome']}
        """
        print("=" * 100)

def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0

    usuarios = []
    contas = []

    while True:

        opcao = menu()

        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))

            saldo, extrato = depositar(saldo, valor, extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))

            saldo, extrato = sacar(
                saldo = saldo,
                valor = valor,
                extrato = extrato,
                limite = limite,
                numero_saques = numero_saques,
                limite_saques = LIMITE_SAQUES,
            )

        elif opcao == "e":
            exibirExtrato(saldo, extrato=extrato)

        elif opcao == "nc":
            numero_conta = len(contas)+1
            conta = criarConta(AGENCIA, numero_conta, usuarios)

            if conta:
                contas.append(conta)

        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "nu":
            criarUsuario(usuarios)

        elif opcao == "q":
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")

main()