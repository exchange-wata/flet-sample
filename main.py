import flet as ft
from utils import create_a_tag

def main(page: ft.Page):
    page.title = "Flet Aタグジェネレーター"

    url_input = ft.TextField(label="URLを入力", width=300)
    text_input = ft.TextField(label="リンクテキストを入力", width=300)
    output_text = ft.Text(value="", selectable=True)

    def generate_link(e):
        url = url_input.value
        link_text = text_input.value
        output_text.value = create_a_tag(url, link_text)
        page.update()

    page.add(
        url_input,
        text_input,
        ft.ElevatedButton("aタグを生成", on_click=generate_link),
        output_text
    )

ft.app(target=main)