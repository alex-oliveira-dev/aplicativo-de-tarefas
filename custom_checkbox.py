import flet as ft
from tarefas import (
    excluir_tarefa_do_arquivo,
    atualizar_status_tarefa,
    atualizar_texto_tarefa,
)


class CaixaDeTarefa(ft.Row):
    def __init__(self, texto):
        super().__init__()
        self.visualizacao_texto = ft.Text(texto, expand=True)
        self.edicao_texto = ft.TextField(texto, visible=False, expand=True)
        self.caixa_concluida = ft.Checkbox(value=False, on_change=self.marcar_concluida)
        self.botao_editar = ft.IconButton(ft.Icons.EDIT, on_click=self.editar)
        self.botao_salvar = ft.IconButton(
            ft.Icons.SAVE, visible=False, on_click=self.salvar, icon_color="green"
        )
        self.botao_excluir = ft.IconButton(
            ft.Icons.DELETE, on_click=self.excluir, icon_color="red"
        )

        botoes = ft.Row(
            controls=[self.botao_editar, self.botao_salvar, self.botao_excluir],
            alignment=ft.MainAxisAlignment.END,
            spacing=0,
        )

        self.controls = [
            ft.Row(
                controls=[
                    ft.Row(
                        controls=[
                            self.caixa_concluida,
                            self.visualizacao_texto,
                            self.edicao_texto,
                        ],
                        alignment=ft.MainAxisAlignment.START,
                        expand=True,  # <-- Adicione aqui
                    ),
                    botoes,
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                expand=True,
            )
        ]

    def editar(self, e):
        self.botao_editar.visible = False
        self.botao_excluir.visible = False
        self.visualizacao_texto.visible = False
        self.edicao_texto.visible = True
        self.botao_salvar.visible = True
        self.update()

    def salvar(self, e):
        texto_antigo = self.visualizacao_texto.value
        texto_novo = self.edicao_texto.value.strip()
        if texto_novo == "":
            self.edicao_texto.focus()
            self.update()
            return
        atualizar_texto_tarefa(texto_antigo, texto_novo)
        self.botao_salvar.visible = False
        self.edicao_texto.visible = False
        self.botao_editar.visible = True
        self.botao_excluir.visible = True
        self.visualizacao_texto.visible = True
        self.visualizacao_texto.value = texto_novo
        self.update()

    def excluir(self, e):
        excluir_tarefa_do_arquivo(self.visualizacao_texto.value)
        self.visible = False
        self.update()

    def marcar_concluida(self, e):
        concluida = self.caixa_concluida.value
        atualizar_status_tarefa(self.visualizacao_texto.value, concluida)
        self.update()
