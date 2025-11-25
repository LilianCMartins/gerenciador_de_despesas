Despesas = {}

contador_id = 1

while True:
    print("=========================")
    print(" Gerenciador de Despesas ")
    print("==========================")
    print("[1] - Listar Despesas")
    print("[2] - Cadastrar Despesa")
    print("[3] - Editar Despesa")
    print("[4] - Excluir Despesa")
    print("[5] - Sair")

    Opcao = input("Escolha uma opção: ")

    if Opcao == "1":
        if not Despesas:
            print("Nenhuma despesa cadastrada.")
        else:
            for id, despesa in Despesas.items():
                print(f"ID: {id}")
                print(f"Título: {despesa['titulo']}")
                print(f"Valor: {despesa['valor']:.2f}")
                print(f"Descrição: {despesa['descrição']}")
                print("===========================")

    elif Opcao == "2":
        titulo = input("Digite o título da despesa: ")
        valor = float(input("Digite o valor da despesa: "))
        descricao = input("Digite a descrição da despesa: ")

        Despesas[contador_id] = {
            "titulo": titulo,
            "valor": valor,
            "descrição": descricao
        }
        contador_id += 1
        print("Despesa cadastrada com sucesso!")

    elif Opcao == "3":
        if not Despesas:
            print("Nenhuma despesa cadastrada para editar.")
        else:
            id_editar = int(input("Digite o ID da despesa que deseja editar: "))
            
            if id_editar in Despesas:
                titulo = input("Digite o novo título da despesa: ")
                valor = float(input("Digite o novo valor da despesa: "))
                descricao = input("Digite a nova descrição da despesa: ")

                Despesas[id_editar] = {
                    "titulo": titulo,
                    "valor": valor,
                    "descrição": descricao
                }
                print("Despesa editada com sucesso!")
            else:
                print("ID de despesa inválido!")

    elif Opcao == "4":
        if not Despesas:
            print("Nenhuma despesa cadastrada para excluir.")
        else:
            id_excluir = int(input("Digite o ID da despesa que deseja excluir: "))

            if id_excluir in Despesas:
                del Despesas[id_excluir]
                print("Despesa excluída com sucesso!")
            else:
                print("ID de despesa inválido!")

    elif Opcao == "5":
        print("Saindo do gerenciador de despesas. Até mais!")
        break

    else:
        print("Opção inválida. Tente novamente.")
