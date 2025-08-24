import flet as ft
from custom_checkbox import *
from tarefas import *
from tarefas import salvar_tarefas, carregar_tarefas


def main(page: ft.Page):

    page.title = "Lista de Tarefas"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = ft.padding.only(top=40, left=20, right=20, bottom=20)
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.safe_area = True

    titulo = ft.Text(
        "Lista de Tarefas",
        style=ft.TextStyle(size=20, weight=ft.FontWeight.BOLD),
        text_align=ft.TextAlign.CENTER,
    )
    subtitulo = ft.Text(
        "Gerencie suas tarefas de forma simples e eficiente.",
        style=ft.TextStyle(size=14, weight=ft.FontWeight.NORMAL),
        text_align=ft.TextAlign.CENTER,
    )
    # texto_footer = ft.Text(
    #     "Desenvolvido por HSO SOLUTIONS",
    #     style=ft.TextStyle(size=12, weight=ft.FontWeight.NORMAL),
    #     text_align=ft.TextAlign.CENTER,
    # )

    # Estado para mostrar/ocultar campo de adicionar tarefa
    campo_adicionar_visivel = ft.Ref[ft.Container]()

    def adicionar_tarefa(e):
        if nova_tarefa.value.strip() == "":
            return
        tarefas = carregar_tarefas()
        tarefas.append({"texto": nova_tarefa.value, "concluida": False})
        salvar_tarefas(tarefas)
        mostrar_tarefas_pendentes(None)
        nova_tarefa.value = ""
        campo_adicionar_visivel.current.visible = False
        page.update()

    nova_tarefa = ft.TextField(
        hint_text="Insira uma tarefa...",
        expand=True,
        autofocus=True,
        on_submit=adicionar_tarefa,
    )

    def mostrar_todas_tarefas(e):
        sessao_lista_de_tarefas.content.controls.clear()
        for tarefa in reversed(carregar_tarefas()):
            caixa = CaixaDeTarefa(tarefa["texto"])
            caixa.caixa_concluida.value = tarefa.get("concluida", False)
            sessao_lista_de_tarefas.content.controls.append(caixa)
        page.update()

    def mostrar_tarefas_concluidas(e):
        sessao_lista_de_tarefas.content.controls.clear()
        for tarefa in reversed(carregar_tarefas()):
            if tarefa.get("concluida", False):
                caixa = CaixaDeTarefa(tarefa["texto"])
                caixa.caixa_concluida.value = True
                sessao_lista_de_tarefas.content.controls.append(caixa)
        page.update()

    def mostrar_tarefas_pendentes(e):
        sessao_lista_de_tarefas.content.controls.clear()
        for tarefa in reversed(carregar_tarefas()):
            if not tarefa.get("concluida", False):
                caixa = CaixaDeTarefa(tarefa["texto"])
                caixa.caixa_concluida.value = False
                sessao_lista_de_tarefas.content.controls.append(caixa)
        page.update()

    botao_tipos_de_tarefas = ft.CupertinoSlidingSegmentedButton(
        selected_index=1,
        bgcolor=ft.Colors.BLUE_50,
        controls=[
            ft.TextButton(
                "Todas",
                on_click=lambda e: (
                    setattr(botao_tipos_de_tarefas, "selected_index", 0),
                    mostrar_todas_tarefas(e),
                ),
            ),
            ft.TextButton(
                "Pendentes",
                on_click=lambda e: (
                    setattr(botao_tipos_de_tarefas, "selected_index", 1),
                    mostrar_tarefas_pendentes(e),
                ),
            ),
            ft.TextButton(
                "Concluídas",
                on_click=lambda e: (
                    setattr(botao_tipos_de_tarefas, "selected_index", 2),
                    mostrar_tarefas_concluidas(e),
                ),
            ),
        ],
    )

    sessao_lista_de_tarefas = ft.Container(
        content=ft.Column(
            controls=[],
            scroll="auto",
            expand=True,
        ),
        border=ft.border.all(1, ft.Colors.GREY_300),
        border_radius=8,
        padding=10,
        bgcolor=ft.Colors.GREY_200,
        expand=True,
        width=400,
    )

    # Botão flutuante no canto inferior direito
    new_button = ft.FloatingActionButton(
        icon=ft.Icons.ADD,
        bgcolor=ft.Colors.GREEN_400,
        visible=True,  # Adicione esta linha
        on_click=lambda e: (
            setattr(campo_adicionar_visivel.current, "visible", True),
            setattr(new_button, "visible", False),  # Esconde o botão +
            nova_tarefa.focus(),
            page.update(),
        ),
        tooltip="Adicionar tarefa",
    )

    campo_adicionar = ft.Container(
        ref=campo_adicionar_visivel,
        visible=False,
        content=ft.Column(
            [
                ft.Text(
                    "Adicionar Tarefa",
                    style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD),
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Row(
                    [
                        nova_tarefa,
                        ft.IconButton(
                            ft.Icons.CLOSE,
                            on_click=lambda e: (
                                setattr(
                                    campo_adicionar_visivel.current, "visible", False
                                ),
                                setattr(
                                    new_button, "visible", True
                                ),  # Mostra o botão +
                                page.update(),
                            ),
                        ),
                    ]
                ),
                ft.ElevatedButton(
                    "Adicionar",
                    on_click=lambda e: (
                        adicionar_tarefa(e),
                        setattr(
                            new_button, "visible", True
                        ),  # Mostra o botão + ao adicionar
                        page.update(),
                    ),
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=ft.Colors.WHITE,
        padding=20,
        border_radius=12,
        shadow=ft.BoxShadow(blur_radius=12, color=ft.Colors.GREY_400),
        alignment=ft.alignment.center,
        width=350,
        height=180,
    )

    conteudo_principal = ft.Column(
        controls=[
            titulo,
            subtitulo,
            botao_tipos_de_tarefas,
            sessao_lista_de_tarefas,
            campo_adicionar,  # Adiciona o campo de adicionar tarefa como modal
            # texto_footer,
        ],
        expand=True,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )
    page.add(conteudo_principal)
    page.floating_action_button = (
        new_button  # Botão flutuante no canto inferior direito
    )

    mostrar_tarefas_pendentes(None)  # Carrega a lista de pendentes ao abrir


ft.app(target=main)
