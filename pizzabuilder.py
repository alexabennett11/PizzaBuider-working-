import flet as ft

def main(page: ft.Page):

    def add_pepperoni(e):

        if pepperoni_switch.value:

            pepperoni_img.visible = True

        else:

            pepperoni_img.visible = False

        page.update()

    def add_onion(e):

        if onion_switch.value:

            onion_img.visible = True

        else:

            onion_img.visible = False

        page.update()

    def add_pepper(e):

        if pepper_switch.value:

            pepper_img.visible = True

        else:

            pepper_img.visible = False

        page.update()

    base_img = ft.Image(src="images/base.jpg", width=350, height=350)

    pepperoni_img = ft.Image(src="images/peporoni.png", visible=False, width=350, height=350)

    onion_img = ft.Image(src="images/onions.png", visible=False, width=350, height=350)

    pepper_img = ft.Image(src="images/pepper.png", visible=False, width=350, height=350)

    pepperoni_switch = ft.Switch(label="pepperoni", on_change=add_pepperoni)

    onion_switch = ft.Switch(label="onion", on_change=add_onion)

    pepper_switch = ft.Switch(label="pepper", on_change=add_pepper)

    pizza = ft.Stack([base_img, pepperoni_img, onion_img, pepper_img])

    controls = ft.Column([pepperoni_switch, onion_switch, pepper_switch])

    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    page.add(pizza, controls)

ft.run(main, assets_dir="assets")
 
 
 