from playwright.sync_api import Page, expect

from zadania.helpers import login


def test_sale_cash(page: Page):
    login(page)
    page.get_by_role("link", name="Kasa").click()
    page.get_by_label("Lek", exact=True).select_option("23")
    page.get_by_role("button", name="Dodaj do koszyka").click()
    page.get_by_role("radio", name="Gotówka").click()
    page.get_by_role("textbox", name=f"Otrzymano [zł]").fill("20")
    expect(page.get_by_test_id("change-preview")).to_have_text("Reszta: 3,10 zł")
    page.get_by_role("button", name="Zakończ sprzedaż").click()
    expect(page.get_by_test_id("receipt-change")).to_have_text("3,10 zł")


    # Sprzedaj 1 × Zyrtec (16,90 zł). Wybierz „Gotówka” i w polu „Otrzymano” wpisz „20”.
    # ✔ Przed zakończeniem change-preview: „Reszta: 3,10 zł”
    # ✔ Po zakończeniu sprzedaży receipt-change: „3,10 zł”
    pass
