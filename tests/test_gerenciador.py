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

def test_listar_tarefas(capsys):
    lista = [
        {
            "tarefa": "Estudar python",
            "descricao": "Praticar funções",
            "andamento": "Em andamento",
            "concluida": False
        }
    ]

    assert len(lista) == 1
    assert lista[0]["tarefa"] == "Estudar python"
    assert lista[0]["descricao"] == "Praticar funções"
    assert lista[0]["concluida"] == False
    pass

def test_listar_tarefas(capsys):


    listar_tarefas(lista)

    saida = capsys.readouterr()

    assert "Estudar python" in saida.out
    assert "Praticar funções" in saida.out
    assert "Em andamento" in saida.out

def test_concluir_tarefa(monkeypatch):
    lista = [
        {
            "tarefa": "Estudar python",
            "descricao": "Praticar funções",
            "concluida": False,
            "andamento": "Em andamento"
        }
    ]

    respostas = iter(["1", "s"])

    monkeypatch.setattr("builtins.input", lambda _: next(respostas))

    concluir_tarefa(lista)

    assert lista[0]["concluida"] == True
    assert lista[0]["andamento"] == "Concluída"

def test_editar_tarefa(monkeypatch):
    lista = [
        {
            "tarefa": "Estudar",
            "descricao": "Python",
            "concluida": False,
            "andamento": "Em andamento"
        }
    ]

    respostas = iter([
        "1",
        "Estudar python",
        "Praticar funções"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(respostas))

    editar_tarefa(lista)

    assert lista[0]["tarefa"] == "Estudar python"
    assert lista[0]["descricao"] == "Praticar funções"

def test_excluir_tarefa(monkeypatch):
    lista = [
        {
            "tarefa": "Estudar python",
            "descricao": "Praticar funções",
            "concluida": False,
            "andamento": "Em andamento"
        }
    ]

    respostas = iter(["1", "s"])

    monkeypatch.setattr("builtins.input", lambda _: next(respostas))

    excluir_tarefa(lista)

    assert not lista