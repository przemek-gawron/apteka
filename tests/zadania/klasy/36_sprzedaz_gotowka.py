from playwright.sync_api import Page, expect

from pages import LoginPage

class Pospage:
    def __init__(self, page: Page):
        self.page=page
    def open_kasa(self):
        self.page.get_by_role("link", name="Kasa").click()
    def add_lek(self,lek_id):
        self.page.get_by_label("Lek", exact=True).select_option(lek_id)
        self.page.get_by_role("button",name="Dodaj do koszyka").click()
    def pay_cash(self,kwota):
        self.page.get_by_role("radio", name="Gotówka").click()
        self.page.get_by_role("textbox", name="Otrzymano [zł]").fill(kwota)
        self.page.get_by_role("button", name="Zakończ sprzedaż").click()



def test_sprzedaz_gotowka(page: Page):
    loginpage=LoginPage(page)
    loginpage.goto()
    loginpage.login("kierownik", "kierownik123")
    pospage=Pospage(page)
    pospage.open_kasa()
    pospage.add_lek("23")
    pospage.pay_cash("20")
    expect(page.get_by_test_id("receipt-change")).to_have_text("3,10 zł")