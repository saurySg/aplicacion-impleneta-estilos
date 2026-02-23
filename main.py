import flet as ft

def main(page: ft.Page):
    page.title = "Flet - estructuras"
    page.window.min_width = 900
    page.window.min_height = 600
    #prueba descomentando la siguiente línea:
    #page.window.maximized=True

    #Manejo de estilos
    estilo_texto = ft.TextStyle(
        bgcolor="#f6e7af",  #color de fondo
        color="#2856b3",  #color de texto
        weight=ft.FontWeight.BOLD,
        font_family="Arial",
        size=28
    )

    #estilo para texto2
    estilo_texto2 = ft.TextStyle(
        bgcolor="#d4edda",  #color de fondo verde claro
        color="#155724",  #color de texto verde oscuro
        italic=True,
        font_family="Verdana",
        size=24
    )

    #estilo para texto3
    estilo_texto3 = ft.TextStyle(
        bgcolor="#f8d7da",  #color de fondo rosa
        color="#721c24",  #color de texto rojo oscuro
        weight=ft.FontWeight.BOLD,
        italic=True,
        font_family="Georgia",
        size=32
    )

    #se crean los componentes
    #texto con aplicación de estilos
    texto1 = ft.Text("Arriba", style=estilo_texto)
    texto2 = ft.Text("Medio", style=estilo_texto2)
    texto3 = ft.Text("Abajo", style=estilo_texto3)
    page.add(texto1, texto2, texto3)

ft.run(main)
