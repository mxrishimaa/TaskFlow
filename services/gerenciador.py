def adicionar_tarefa(lista_tarefas, tarefa_name, tarefa_desc):

    if not tarefa_name:
        raise ValueError("O nome da tarefa não pode estar vazio.")
    
    tarefa_name = tarefa_name.capitalize().strip()
    tarefa_desc = tarefa_desc.strip()        
    
    nova_tarefa = ({
        "tarefa": tarefa_name, 
        "descricao": tarefa_desc,
        "concluida": False,
        "andamento": "Em andamento"
        })

    lista_tarefas.append(nova_tarefa)

    return(nova_tarefa)

def listar_tarefas(lista_tarefas):
    if not lista_tarefas:
        return []
    else:
        return lista_tarefas
            

def concluir_tarefa(lista_tarefas, tarefa_indice):
    if not lista_tarefas:
        raise ValueError("A lista está vazia")
    
    if tarefa_indice < 1 or tarefa_indice > len(lista_tarefas):
        raise ValueError("A tarefa não existe.")
    
    tarefa = tarefa_indice - 1
    lista_tarefas[tarefa]["concluida"] = True
    lista_tarefas[tarefa]["andamento"] = "Concluída"

    return lista_tarefas

def editar_tarefa(lista_tarefas, tarefa_indice, novo_nome, nova_desc):
    if not lista_tarefas:
        raise ValueError("A lista está vazia")

    if tarefa_indice < 1 or tarefa_indice > len(lista_tarefas):
        raise ValueError("A tarefa não existe")

    novo_nome = novo_nome.strip()

    if novo_nome == "   " or not novo_nome:
        raise ValueError("O nome não pode estar vazio")

    tarefa = tarefa_indice - 1
    lista_tarefas[tarefa]["tarefa"] = novo_nome.capitalize()
    lista_tarefas[tarefa]["descricao"] = nova_desc.strip()

    return lista_tarefas

def excluir_tarefa(lista_tarefas, tarefa_indice):
    if not lista_tarefas:
        raise ValueError("A lista está vazia.")

    if tarefa_indice < 1 or tarefa_indice > len(lista_tarefas):
        raise ValueError("A tarefa não existe.")

    tarefa = tarefa_indice - 1
    lista_tarefas.pop(tarefa)

    return lista_tarefas

            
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