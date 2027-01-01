from playwright.sync_api import Page, expect

from pages import LoginPage


class PosPage:

    def __init__(self, page: Page):
        self.page=page
    def open_kasa(self):
        self.page.get_by_role("link", name="Kasa").click()
    def add_lek(self,lek_id):
        self.page.get_by_label("Lek",exact=True).select_option(lek_id)
        self.page.get_by_role("button", name="Dodaj do koszyka").click()


def test_dodaj_lek(page: Page):
    loginpage=LoginPage(page)
    loginpage.goto()
    loginpage.login("kierownik","kierownik123")
    pospage=PosPage(page)
    pospage.open_kasa()
    pospage.add_lek("1")
    expect(page.get_by_test_id("cart-row")).to_have_count(1)




