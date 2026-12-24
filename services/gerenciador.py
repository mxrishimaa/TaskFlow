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