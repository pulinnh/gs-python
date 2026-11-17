# ORION - O alerta que chega em alguém.
# Painel da Defesa Civil em console (Global Solution 2026/2 - FIAP)

# ---------------- LISTAS ----------------
# Cada lista é como uma coluna de uma planilha
# A mesma posição em todas as listas é o mesmo morador.
moradores_nome = []
moradores_rua = []
moradores_necessidade = []
moradores_guardiao = []
moradores_situacao = []   # "SEGURO", "PENDENTE", ou "RETIRADO"


def cadastrar_morador():
    print("\n--- Cadastro de morador ---")
    # LGPD: só cadastra se o morador autorizar
    consentimento = input("O morador autoriza o uso dos dados (LGPD)? (S/N): ").upper()

    if consentimento == "S":
        nome = input("Nome do morador: ")
        rua = input("Rua: ")
        necessidade = input("Necessidade (acamado, cadeirante, idoso, criança): ")
        guardiao = input("Nome do guardião (vizinho que vai buscar): ")

        # Cada dado vai para a sua lista, todos na mesma posição
        moradores_nome.append(nome)
        moradores_rua.append(rua)
        moradores_necessidade.append(necessidade)
        moradores_guardiao.append(guardiao)
        moradores_situacao.append("SEGURO")

        print(f"{nome} cadastrado(a)! Guardião: {guardiao}.")
    else: 
        print("Sem autorização, o morador não pode ser cadastrado (LGPD). ")


def listar_moradores():
    print("\n--- Moradores cadastrados ---")
    # Se a lista estiver vazia, avisa e não mostra nada
    if len(moradores_nome) == 0:
        print("Nenhum morador cadastrado ainda.")
    else:
        # i passa por todas as posições: 0, 1, 2...
        for i in range(len(moradores_nome)):
            print(f"\nMorador {i + 1}: {moradores_nome[i]}")
            print(f" Rua: {moradores_rua[i]}")
            print(f" Necessidade: {moradores_necessidade[i]}")
            print(f" Guardião: {moradores_guardiao[i]}")
            print(f" Situação: {moradores_situacao[i]}")

def menu_cadastros():
    opcao = ""
    # O submenu se repete até o usuário digitar 0 (voltar)
    while opcao != "0":
        print("\n--- Cadastros ---")
        print("1 - Cadastrar morador e guardião")
        print("2 - Listar moradores")
        print("0 - Voltar ao menu principal")
        opcao = input("Escolha uma opção: ").strip()

        match opcao:
            case "1":
                cadastrar_morador()
            case "2":
                listar_moradores()
            case "0":
                print("Voltando ao menu principal...")
            case _:
                print("Opção inválida. Digite 0, 1 ou 2.")        

def menu_principal():
    opcao = ""
    # O menu se repete até o usuário digitar 0
    while opcao != "0":
        print("\n===== ORION - Painel da Defesa Civil =====")
        print("1 - Cadastros")
        print("2 - Registrar leitura")
        print("3 - Ver alertas")
        print("4 - Confirmar retirada")
        print("5 - Painel de pendências")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        # if/elif/else: testa as opções uma por uma, de cima para baixo
        if opcao == "1":
            menu_cadastros()
        elif opcao == "2":
            print("Registrar leitura: em construção.")
        elif opcao == "3":
            print("Ver alertas: em construção.")
        elif opcao == "4":
            print("Confirmar retirada: em construção.")
        elif opocao == "5":
            print("Painel de pendências em construção.")
        elif opcao == "0":
            print("Encerrado o Orion. Até logo!")
        else: 
            print("Opção inválida. Digite um número de 0 a 5.")

menu_principal()
