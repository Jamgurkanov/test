import flet as ft
from datetime import datetime


def main(page: ft.Page):
    page.title = "my first desktop"
    page.theme_mode = ft.ThemeMode.LIGHT

    greeting_history = []

    def on_submit_name(_):
        name = name_input.value.strip()
        timestamp = datetime.now().strftime("%y:%m:%d - %H:%M:%S")

        if name:
            greeting_text.value = f'{timestamp} Hello {name}'
            greeting_text.color = None
            name_input.value = ""
            greeting_history.append(name)
            history_text.value = "История приветствий:\n" + '\n'.join(greeting_history)
        else:
            greeting_text.value = 'Введите корректное имя'
            greeting_text.color = ft.Colors.RED

        page.update()

    name_input = ft.TextField(
        label="Введите имя",
        on_submit=on_submit_name
    )

    greeting_text = ft.Text("Welcome to my first desktop", color=ft.Colors.GREEN)
    history_text = ft.Text(value="Name history",)

    page.add(
        greeting_text,
        name_input,
        history_text
    )


ft.app(target=main)

