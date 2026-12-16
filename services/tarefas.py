import json
ARQUIVO = "tarefas.json"

def salvar_tarefas(lista_tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(lista_tarefas, arquivo, ensure_ascii=False, indent=4)

def carregar_tarefas():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []