opcao = 0
lista_tarefas = [ ]

while opcao != 6:
    print("=== TASKFLOW ===")
    print("1 - Adicionar Tarefa")
    print("2 - Listar Tarefa")
    print("3 - Concluir Tarefa")
    print("4 - Editar Tarefa")
    print("5 - Excluir Tarefa")
    print("6 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("\nOpção escolhida: Adicionar tarefa\n")

        tarefa_name = ""

        while tarefa_name == "":
            tarefa_name = input("Qual o nome da tarefa?\n").capitalize().strip()
            
            if tarefa_name != "":
                tarefa_desc = input("Digite a descrição da tarefa: ").strip()
                lista_tarefas.append({
                    "tarefa": tarefa_name, 
                    "descricao": tarefa_desc,
                    "concluida": False,
                    "andamento": "Em andamento"
                    })
                
                print("Tarefa adicionada com sucesso! Para listar as tarefas, digite '2' no menu principal.")
            else:
                print("O nome da tarefa não pode estar vazio. Tente novamente")

    elif opcao == 2:
        print("\nOpção escolhida: Listar tarefa\n")

        if not lista_tarefas:
            print("A lista está vazia")
        else:
            for indice, tarefa in enumerate(lista_tarefas, start=1):
                print(f"\n{indice} - {tarefa['tarefa']}")
                print(f"Descrição: {tarefa['descricao']}")
                print(f"Situação: {tarefa['andamento']}")

    elif opcao == 3:
        print("\nOpção escolhida: Concluir tarefa\n")

        if not lista_tarefas:
            print("A lista está vazia")
        else:
            for indice, tarefa in enumerate(lista_tarefas, start=1):
                print(f"\n{indice} - {tarefa['tarefa']}")
                print(f"Descrição: {tarefa['descricao']}")
                print(f"Situação: {tarefa['andamento']}")

        
        tarefa_esc = int(input("Qual tarefa você deseja concluir?"))

        if 1 <= tarefa_esc <= len(lista_tarefas):
            confirm = input("Confirme a conclusão: (S/N) ou (Y/N)").strip().lower()
            if confirm == "s" or confirm == "y":
                lista_tarefas[tarefa_esc - 1]['concluida'] = True
                lista_tarefas[tarefa_esc - 1]['andamento'] = "Concluída"
                print("A tarefa foi concluída!")
        else:
             print("A tarefa não existe")        

    elif opcao == 4:
        print("Editar tarefa")
    elif opcao == 5:
        print("Excluir tarefa")
    elif opcao == 6:
        print("Encerrando...")
    else:
        print("Opção inválida")



