from services.tarefas import salvar_tarefas, carregar_tarefas
from services.gerenciador import adicionar_tarefa, listar_tarefas, concluir_tarefa, editar_tarefa, excluir_tarefa

lista_tarefas = carregar_tarefas()
opcao = 0

while opcao != 6:
    print("=== TASKFLOW ===")
    print("1 - Adicionar Tarefa")
    print("2 - Listar Tarefa")
    print("3 - Concluir Tarefa")
    print("4 - Editar Tarefa")
    print("5 - Excluir Tarefa")
    print("6 - Sair")

    try:
        opcao = int(input("Escolha uma opção: \n"))
    except ValueError:
        print("Valor inválido! Digite apenas números de 1 à 6\n")
        continue
    
    if opcao == 1:
        print("\nOpção escolhida: 1 - Adicionar tarefa\n")
        adicionar_tarefa(lista_tarefas)
        salvar_tarefas(lista_tarefas)

    elif opcao == 2:
        print("\nOpção escolhida: 2 - Listar tarefas\n")
        listar_tarefas(lista_tarefas)
        
    elif opcao == 3:
        print("\nOpção escolhida: 3 - Concluir tarefa\n")
        concluir_tarefa(lista_tarefas)
        salvar_tarefas(lista_tarefas)

    elif opcao == 4:
        print("Opção escolhida: 4 - Editar tarefa\n")
        editar_tarefa(lista_tarefas)
        salvar_tarefas(lista_tarefas)
        

    elif opcao == 5:
        print("Opção escolhida: 5 - Excluir tarefa\n")
        excluir_tarefa(lista_tarefas)
        salvar_tarefas(lista_tarefas)

    elif opcao == 6:
        salvar_tarefas(lista_tarefas)
        print("Encerrando...")
    else:
        print("Opção inválida")



