import flet as ft

def main(page: ft.Page):
    page.title = "Flet App"
    page.add(ft.Text("أنا أعمل باستخدام Flet"))

ft.app(target=main)
