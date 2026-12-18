from services.gerenciador import adicionar_tarefa, listar_tarefas, concluir_tarefa, excluir_tarefa, editar_tarefa

def test_adicionar_tarefa(monkeypatch):
    lista = []

    respostas = iter([
        "Estudar python",
        "Praticar funções"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(respostas))

    adicionar_tarefa(lista)

    assert len(lista) == 1
    assert lista[0]["tarefa"] == "Estudar python"
    assert lista[0]["descricao"] == "Praticar funções"
    assert lista[0]["concluida"] == False
    pass

def test_listar_tarefas(capsys):
    lista = [
        {
            "tarefa": "Estudar python",
            "descricao": "Praticar funções",
            "situacao": "Em andamento",
            "concluida": False
        }
    ]

    listar_tarefas(lista)

    saida = capsys.readouterr()

    assert "Estudar python" in saida.out
    assert "Praticar funções" in saida.out
    assert "Em andamento" in saida.out

    