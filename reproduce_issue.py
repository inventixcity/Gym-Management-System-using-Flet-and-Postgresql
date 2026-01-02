import flet as ft

def main(page: ft.Page):
    page.add(
        ft.ResponsiveRow([
            ft.TextField(label="TextField", col=12),
            ft.Dropdown(label="Dropdown", options=[ft.dropdown.Option("A")], col=12),
            ft.TextField(label="TextField with width", width=1000, col=12),
            ft.Dropdown(label="Dropdown with width", width=1000, options=[ft.dropdown.Option("A")], col=12),
        ])
    )

ft.app(target=main)
