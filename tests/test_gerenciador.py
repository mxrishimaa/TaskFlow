from services.gerenciador import adicionar_tarefa, listar_tarefas, concluir_tarefa, excluir_tarefa, editar_tarefa
import pytest

def test_adicionar_tarefa():
    lista = []

    resultado = adicionar_tarefa(
        lista,
        "Estudar python",
        "Praticar funções"
    )

    assert len(lista) == 1
    assert lista[0]["tarefa"] == "Estudar python"
    assert lista[0]["descricao"] == "Praticar funções"
    assert lista[0]["concluida"] == False
    assert lista[0]["andamento"] == "Em andamento"

    assert resultado == lista[0]
    pass

def test_nome_vazio_adicionar_tarefa():
    lista = []

    with pytest.raises(ValueError):
        adicionar_tarefa(lista, "", "Praticar funções")

    assert len(lista) == 0

def test_listar_tarefas():

    lista = [{
        "tarefa": "Estudar python",
        "descricao": "Praticar funções",
        "andamento": "Em andamento",
        "concluida": False
    }]

    resultado = listar_tarefas(lista)

    assert resultado == lista
    assert len(resultado) == 1

def test_lista_vazia_listar_tarefas():

    lista = []

    resultado = listar_tarefas(lista)

    assert resultado == []
    assert len(resultado) == 0
    
def test_concluir_tarefa():
    lista = [
        {
            "tarefa": "Estudar python",
            "descricao": "Praticar funções",
            "concluida": False,
            "andamento": "Em andamento"
        }
    ]

    resultado = concluir_tarefa(lista, 1)

    assert resultado == lista
    assert lista[0]["concluida"] == True
    assert lista[0]["andamento"] == "Concluída"

def test_concluir_tarefa_lista_vazia():
    lista = []

    with pytest.raises(ValueError):
        concluir_tarefa(lista, 1)
        
    assert not lista

def test_editar_tarefa():
    lista = [
        {
            "tarefa": "Estudar",
            "descricao": "Python",
            "concluida": False,
            "andamento": "Em andamento"
        }
    ]

    tarefa_indice = 1
    novo_nome = "Estudar python"
    nova_desc = "Praticar funções"

    resultado = editar_tarefa(lista, tarefa_indice, novo_nome, nova_desc)

    assert lista[0]["tarefa"] == novo_nome.capitalize().strip()
    assert lista[0]["descricao"] == nova_desc.strip()
    assert resultado == lista

def test_excluir_tarefa():
    lista = [
        {
            "tarefa": "Estudar python",
            "descricao": "Praticar funções",
            "concluida": False,
            "andamento": "Em andamento"
        }
    ]

    indice_tarefa = 1

    resultado = excluir_tarefa(lista, indice_tarefa)

    assert resultado == []
    assert not lista