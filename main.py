import json

ARQUIVO = "tarefas.json"

def salvar_tarefas():
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(lista_tarefas, arquivo, ensure_ascii=False, indent=4)

def carregar_tarefas():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []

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

                salvar_tarefas()
                
                print("Tarefa adicionada com sucesso! Para listar as tarefas, digite '2' no menu principal.")
            else:
                print("O nome da tarefa não pode estar vazio. Tente novamente")

    elif opcao == 2:
        print("\nOpção escolhida: 2 - Listar tarefa\n")

        if not lista_tarefas:
            print("A lista está vazia")
        else:
            for indice, tarefa in enumerate(lista_tarefas, start=1):
                print(f"\n{indice} - {tarefa['tarefa']}")
                print(f"Descrição: {tarefa['descricao']}")
                print(f"Situação: {tarefa['andamento']}")

    elif opcao == 3:
        print("\nOpção escolhida: 3 - Concluir tarefa\n")

        if not lista_tarefas:
            print("A lista está vazia")
        else:
            for indice, tarefa in enumerate(lista_tarefas, start=1):
                print(f"\n{indice} - {tarefa['tarefa']}")
                print(f"Descrição: {tarefa['descricao']}")
                print(f"Situação: {tarefa['andamento']}")

            try:
                tarefa_esc = int(input("\nQual tarefa você deseja concluir? "))
            except ValueError:
                print("Entrada inválida! Digite apenas números.")
                continue

            if 1 <= tarefa_esc <= len(lista_tarefas):
                    confirm = input("Confirme a conclusão: (Y/S) ou (N) ").strip().lower()
                    if confirm in ["s", 'y']:
                        lista_tarefas[tarefa_esc - 1]['concluida'] = True
                        lista_tarefas[tarefa_esc - 1]['andamento'] = "Concluída"
                        print("A tarefa foi concluída!")

                        salvar_tarefas()

                    elif confirm == "n":
                        print("Operação cancelada")
                    else:
                        print("Opção inválida, tente novamente!")
            else:
                print("A tarefa não existe")        

    elif opcao == 4:
        print("Opção escolhida: 4 - Editar tarefa\n")

        if not lista_tarefas:
            print("A lista está vazia")
        else:
            print("Qual tarefa você deseja editar? \n")
            for indice, tarefa in enumerate(lista_tarefas, start=1):
                print(f"{indice} - {tarefa['tarefa']}")
                print(f"Descrição: {tarefa['descricao']}")
                print(f"Situação: {tarefa['andamento']}\n")

            try:
                tarefa_edit = int(input("Digite o índice da tarefa: "))
            except ValueError:
                print("Entrada inválida, digite apenas números.")
                continue

            if 1 <= tarefa_edit <= len(lista_tarefas):
                tarefa_selecionada = lista_tarefas[tarefa_edit - 1]
                print(f"A tarefa selecionada foi: {tarefa_edit} - {tarefa_selecionada['tarefa']}\n")                

                new_name = input("Digite o novo nome (Ou clique ENTER para manter o mesmo)").capitalize().strip()
                new_desc = input("Digite a nova descrição (Ou clique ENTER para manter o mesmo)").strip()

                if new_name != "":
                    tarefa_selecionada['tarefa'] = new_name
                if new_desc != "":
                    tarefa_selecionada['descricao'] = new_desc
                print("A tarefa foi atualizada com sucesso!")

                salvar_tarefas()

            else:
                print("A tarefa não existe.")

    elif opcao == 5:
        print("Opção escolhida: 5 - Excluir tarefa\n")

        if not lista_tarefas:
            print("A lista está vazia.")
        else:
            print("Tarefas disponíveis: ")
            for indice, tarefa in enumerate(lista_tarefas, start=1):
                print(f"{indice} - {tarefa['tarefa']}")
                print(f"Descrição: {tarefa['descricao']}")
                print(f"Situação: {tarefa['andamento']}")
                
            try:
                tarefa_del = int(input("Digite o índice da tarefa que deseja excluir: \n"))
            except ValueError:
                print("Valor inválido! Digite apenas números\n")
                continue

            if 1 <= tarefa_del <= len(lista_tarefas):
                tarefa_select = lista_tarefas[tarefa_del - 1]
                print(f"A tarefa escolhida foi {tarefa_del} - {tarefa_select['tarefa']}")

                confirmacao_del = input("Confirme a exclusão com (Y/S) ou cancele com (N): ").strip().lower()

                if confirmacao_del in ["y", "s"]:
                    lista_tarefas.pop(tarefa_del - 1)
                    print("A tarefa foi excluida com sucesso.\n")

                    salvar_tarefas()
                
                elif confirmacao_del == "n":
                    print("Operação cancelada.\n")
                else:
                    print("Opção inválida, tente novamente!\n")
            else:
                print("A tarefa não existe.\n")

    elif opcao == 6:
        salvar_tarefas()
        print("Encerrando...")
    else:
        print("Opção inválida")



