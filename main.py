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
        print("Opção escolhida: Adicionar tarefa\n")

        while tarefa_name == "":
            tarefa_name = str(input("Qual o nome da tarefa?\n")).capitalize().strip()
            print("O nome da tarefa não pode estar vazio. Tente novamente") 

    elif opcao == 2:
        print("Listar tarefa")
    elif opcao == 3:
        print("Concluir tarefa")
    elif opcao == 4:
        print("Editar tarefa")
    elif opcao == 5:
        print("Excluir tarefa")
    elif opcao == 6:
        print("Encerrando...")
    else:
        print("Opção inválida")



