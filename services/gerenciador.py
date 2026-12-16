def adicionar_tarefa(lista_tarefas):
    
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

def listar_tarefas(lista_tarefas):
    if not lista_tarefas:
        print("A lista está vazia")
    else:
        for indice, tarefa in enumerate(lista_tarefas, start=1):
            print(f"\n{indice} - {tarefa['tarefa']}")
            print(f"Descrição: {tarefa['descricao']}")
            print(f"Situação: {tarefa['andamento']}")

def concluir_tarefa(lista_tarefas):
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
            return

        if 1 <= tarefa_esc <= len(lista_tarefas):
                confirm = input("Confirme a conclusão: (Y/S) ou (N) ").strip().lower()
                if confirm in ["s", 'y']:
                    lista_tarefas[tarefa_esc - 1]['concluida'] = True
                    lista_tarefas[tarefa_esc - 1]['andamento'] = "Concluída"
                    print("A tarefa foi concluída!")

                elif confirm == "n":
                    print("Operação cancelada")
                else:
                    print("Opção inválida, tente novamente!")
        else:
            print("A tarefa não existe") 

def editar_tarefa(lista_tarefas):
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
            print("Entrada inválida, digite apenas números.\n")
            return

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

        else:
            print("A tarefa não existe.")

def excluir_tarefa(lista_tarefas):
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
            return

        if 1 <= tarefa_del <= len(lista_tarefas):
            tarefa_select = lista_tarefas[tarefa_del - 1]
            print(f"A tarefa escolhida foi {tarefa_del} - {tarefa_select['tarefa']}")

            confirmacao_del = input("Confirme a exclusão com (Y/S) ou cancele com (N): ").strip().lower()

            if confirmacao_del in ["y", "s"]:
                lista_tarefas.pop(tarefa_del - 1)
                print("A tarefa foi excluida com sucesso.\n")
            
            elif confirmacao_del == "n":
                print("Operação cancelada.\n")
            else:
                print("Opção inválida, tente novamente!\n")
        else:
            print("A tarefa não existe.\n")