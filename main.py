import sys, os
import flet as ft

def resource_path(relative_path):
    # Возвращает корректный путь как в IDE, так и в exe
    try:
        base_path = sys._MEIPASS   # PyInstaller временная директория
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

def main(page: ft.Page):
    page.title = "AMAZON PARROT"
    page.window.width = 300
    page.window.height = 460
    page.window.icon = resource_path("assets/icon.ico")
    page.window.resizable = False
    page.bgcolor = ft.colors.YELLOW
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    click_sound = ft.Audio(src=resource_path("assets/click.mp3"))
    page.overlay.append(click_sound)

    # 🦜 Анимация вращения
    def spin_logo_plus():
        logo.rotate.angle += 12.56
        page.update()

    def spin_logo_minus():
        logo.rotate.angle -= 12.56
        page.update()

    def calculate_without_vat(e):
        click_sound.play()
        spin_logo_minus()
        try:
            value = float(input_box.value)
            result = value / 1.2
            output.value = f"{result:.2f}"
        except Exception:
            output.value = "Ошибка!"
        page.update()

    def calculate_with_vat(e):
        click_sound.play()
        spin_logo_plus()
        try:
            value = float(input_box.value)
            result = value * 1.2
            output.value = f"{result:.2f}"
        except Exception:
            output.value = "Ошибка!"
        page.update()

    input_box = ft.TextField(
        width=220,
        bgcolor=ft.colors.WHITE,
        text_style=ft.TextStyle(color=ft.colors.BLACK87),
    )

    calc_button_no_vat = ft.ElevatedButton(
        text="REMOVE VAT",
        bgcolor=ft.colors.AMBER_700,
        color=ft.colors.WHITE,
        on_click=calculate_without_vat,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=0),
            padding=ft.Padding(10, 10, 10, 10),
        ),
    )

    calc_button_with_vat = ft.ElevatedButton(
        text="ADD VAT",
        bgcolor=ft.colors.GREEN_700,
        color=ft.colors.WHITE,
        on_click=calculate_with_vat,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=0),
            padding=ft.Padding(10, 10, 10, 10),
        ),
    )

    output = ft.Text(
        value="",
        width=200,
        color=ft.colors.LIGHT_BLUE_ACCENT_200,
        size=22,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER,
    )

    logo = ft.Image(
        src=resource_path("assets/icon.png"),
        width=80,
        height=80,
        fit=ft.ImageFit.CONTAIN,
        rotate=ft.Rotate(angle=0),
        animate_rotation=ft.Animation(duration=500, curve=ft.AnimationCurve.LINEAR)
    )

    title = ft.Text(
        "AMAZON PARROT",
        size=20,
        weight=ft.FontWeight.BOLD,
        color=ft.colors.LIGHT_BLUE_ACCENT_200,
    )

    card = ft.Container(
        content=ft.Column(
            [
                logo,
                title,
                input_box,
                ft.Row(
                    [calc_button_no_vat, calc_button_with_vat],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                ),
                output,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        ),
        padding=20,
        bgcolor=ft.colors.LIGHT_GREEN_ACCENT_200,
        shadow=ft.BoxShadow(blur_radius=15, color=ft.colors.BLACK26, spread_radius=1),
    )

    page.add(card)

ft.app(target=main, assets_dir=resource_path("assets"))
