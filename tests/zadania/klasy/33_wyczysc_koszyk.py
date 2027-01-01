from playwright.sync_api import Page, expect

from pages import LoginPage

class Pospage:
    def __init__(self, page: Page):
        self.page=page
    def open_kasa(self):
        self.page.get_by_role("link", name="Kasa").click()
    def add_lek(self,lek_id):
        self.page.get_by_label("Lek",exact=True).select_option(lek_id)
        self.page.get_by_role("button", name="Dodaj do koszyka").click()
    def clear(self):
        self.page.get_by_role("button", name="Wyczyść").click()

        

def test_wyczysc_koszyk(page: Page):
    loginpage=LoginPage(page)
    loginpage.goto()
    loginpage.login("kierownik", "kierownik123")
    pospage=Pospage(page)
    pospage.open_kasa()
    pospage.add_lek("1")
    pospage.clear()
    expect(page.get_by_test_id("cart-empty")).to_be_visible()
