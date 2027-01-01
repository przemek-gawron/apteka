from playwright.sync_api import Page, expect

from zadania.helpers import login


# def test_delete_drug(page: Page):
#     login(page)
#     page.get_by_role("link", name="Leki", exact=True).click()
#     page.get_by_placeholder("Nazwa lub substancja czynna").fill("Otrivin")
#     page.get_by_role("button", name="Filtruj").click()
#     page.get_by_role("link", name="Otrivin").click()
#     page.once("dialog", lambda dialog: dialog.accept())
#     page.get_by_role("button", name="Usuń").click()
#     expect(page.get_by_test_id("flash-success")).to_have_text("Usunięto lek Otrivin.")
#     page.get_by_role("button", name="Wyloguj").click()
#     login(page, "farmaceuta", "farmaceuta123")
#
#     page.get_by_role("link", name="Leki", exact=True).click()
#     page.get_by_placeholder("Nazwa lub substancja czynna").fill("Apap")
#     page.get_by_role("button", name="Filtruj").click()
#     page.get_by_role("link", name="Apap").click()
#     expect(page.get_by_role("button", name="Usuń")).to_have_count(0)
#
#     # Wejdź na /leki/29 (Otrivin) i kliknij „Usuń”.
#     # Okno confirm() — zaakceptuj PRZED kliknięciem:
#     #   page.once("dialog", lambda dialog: dialog.accept())
#     # ✔ flash-success: „Usunięto lek Otrivin.”
#     # ➕ Bonus: jako farmaceuta przycisk „Usuń” ma to_have_count(0).
#     pass
