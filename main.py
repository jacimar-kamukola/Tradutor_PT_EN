import flet as ft
import tradu


def main(page: ft.Page):
    page.title = "Tradutor Desktop"
    page.window.width = 500
    page.window.height = 720
    page.window.resizable = False
    page.window.maximizable = False
    page.window.minimizable = False
    
    imagem = ft.Image(src=r"assets\tradutor.png", width=40, height=40, margin=20) 

    
    drop_0 = ft.Dropdown(
                label="Idioma",
                options=[
                    ft.dropdown.Option("Ingles"),
                    ft.dropdown.Option("Portugues"),
                ],
                margin=10,
                border_color="#d8cbcb",
                
    )

    drop_1 = ft.Dropdown(
                label="Idioma",
                options=[
                    ft.dropdown.Option("Ingles"),
                    ft.dropdown.Option("Portugues"),
                ],
                margin=10,
                border_color="#d8cbcb",
                
                
    )

    frame_1 = ft.Container(
        content=ft.Row([
            drop_0,
            imagem,
            drop_1

        ]),
        padding = 5
        
    )

    texto_0 = ft.TextField(
        width=450,
        multiline=True,
        min_lines=7,
        max_lines=7,
        margin=10,
        bgcolor="white",
        border_color="#d8cbcb"
    )

    texto_1 = ft.TextField(
        width=450,
        multiline=True,
        min_lines=7,
        max_lines=7,
        margin=10,
        bgcolor="white",
        border_color="#d8cbcb",
        read_only=True
    )
    async def copiar(e):
        await page.clipboard.set(texto_1.value)
        page.update()

    texto_1.suffix = ft.IconButton(
        icon=ft.Icons.COPY,
        tooltip="Copiar",
        on_click=copiar
    )

    def traduzir():
        texto = texto_0.value
        lin_0 = drop_0.value
        lin_1 = drop_1.value
        texto_1.value = tradu.trad(texto, lin_0, lin_1)
        page.update

    frame_2 = ft.Container(
        content=ft.Column([
            texto_0,
            ft.ElevatedButton(
                "Traduzir",
                height=35,
                margin=10,
                bgcolor="blue",
                color="white",
                on_click=traduzir,
                
            ),
            
            texto_1, 
            ft.Text(
                "© 2026 Jacimar Evandro Bento Kamukola. All rights reserved.",
                margin=10,
                color="#948d8d"
            ),
             
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    )
    

    page.add(
        frame_1,
        frame_2
    )


ft.app(target=main)