from playwright.sync_api import Page, expect

from zadania.helpers import login


# def test_insufficient_stock(page: Page):
#     login(page)
#     page.get_by_role("link", name="Kasa").click()
#     page.get_by_label("Lek", exact=True).select_option("28")
#     page.get_by_role("textbox",name="Ilość").fill("5")
#     page.get_by_role("button", name="Dodaj do koszyka").click()
#     expect(page.get_by_test_id("pos-error")).to_contain_text("Sudafed: niewystarczający stan magazynowy (dostępne: 3).")
#     # Spróbuj sprzedać 5 × Sudafed (wartość 28, na stanie 3 sztuki).
#     # ✔ pos-error: „Sudafed: niewystarczający stan magazynowy (dostępne: 3).”
#     pass
