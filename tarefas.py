import flet as ft
import json

ARQUIVO_TAREFAS = "tarefas.json"


def carregar_tarefas():
    try:
        with open(ARQUIVO_TAREFAS, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def salvar_tarefas(lista):
    with open(ARQUIVO_TAREFAS, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=2)


def atualizar_status_tarefa(texto, concluida):
    tarefas = carregar_tarefas()
    for tarefa in tarefas:
        if tarefa["texto"] == texto:
            tarefa["concluida"] = concluida
    salvar_tarefas(tarefas)


def excluir_tarefa_do_arquivo(texto):
    tarefas = carregar_tarefas()
    tarefas = [t for t in tarefas if t["texto"] != texto]
    salvar_tarefas(tarefas)


def atualizar_texto_tarefa(texto_antigo, texto_novo):
    tarefas = carregar_tarefas()
    for tarefa in tarefas:
        if tarefa["texto"] == texto_antigo:
            tarefa["texto"] = texto_novo
    salvar_tarefas(tarefas)
