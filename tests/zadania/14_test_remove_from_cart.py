from playwright.sync_api import Page, expect

from zadania.helpers import login


# def test_remove_from_cart(page: Page):
#     login(page)
#     page.get_by_role("link", name="Kasa").click()
#     page.get_by_label("Lek", exact=True).select_option("1")
#     page.get_by_role("button", name="Dodaj do koszyka").click()
#     page.get_by_label("Lek", exact=True).select_option("2")
#     page.get_by_role("button", name="Dodaj do koszyka").click()
#     page.get_by_role("button", name="Usuń Apap").click()
#     expect(page.get_by_test_id("cart-row")).to_have_count(1)
#     page.get_by_role("button", name="Wyczyść").click()
#     expect(page.get_by_test_id("cart-empty")).to_have_text("Koszyk jest pusty.")
#
#     # Dodaj do koszyka Apap (1) i Ibuprom (2).
#     # Kliknij „×” (remove-item) przy pierwszej pozycji.
#     # ✔ W koszyku zostaje 1 wiersz (cart-row) z Ibupromem.
#     # Kliknij „Wyczyść”.
#     # ✔ Widać „Koszyk jest pusty.” (cart-empty).
#     pass
