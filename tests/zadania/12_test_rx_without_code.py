from playwright.sync_api import Page, expect

from zadania.helpers import login


# def test_rx_without_code(page: Page):
#     login(page)
#     page.get_by_role("link", name="Kasa").click()
#     page.get_by_label("Lek", exact=True).select_option("8")
#     page.get_by_role("button", name="Dodaj do koszyka").click()
#     expect(page.get_by_test_id ("pos-error")).to_have_text("Amotaks: lek na receptę — podaj kod recepty.")
#     page.get_by_role("textbox",name="Kod recepty").fill("1234")
#     page.get_by_role("button", name="Dodaj do koszyka").click()
#     expect(page.get_by_test_id ("cart-item-name")).to_have_text("Amotaks")
#     # W kasie dodaj Amotaks (wartość 8) bez kodu recepty.
#     # ✔ pos-error: „Amotaks: lek na receptę — podaj kod recepty.”
#     # Potem wpisz kod „1234” i dodaj ponownie.
#     # ✔ Lek jest w koszyku (cart-item-name).
#     # * Pole „Kod recepty” pojawia się dopiero po wybraniu leku Rx.
#     pass
