from playwright.sync_api import Page, expect

from pages import LoginPage

class DrugsPage:
    def __init__(self, page: Page):
       self.page=page 
    def open_leki(self):
        self.page.get_by_role("link", name="Leki").click()
    def search_leki(self,tekst):
        self.page.get_by_placeholder("Nazwa lub substancja czynna").fill(tekst)
        self.page.get_by_role("button", name="Filtruj").click()


def test_szukaj_lek(page: Page):
    loginpage=LoginPage(page)
    loginpage.goto()
    loginpage.login("kierownik", "kierownik123")
    drugspage=DrugsPage(page)
    drugspage.open_leki()
    drugspage.search_leki("para")
    expect(page.get_by_test_id("drugs-count")).to_have_text("Znaleziono: 3")

    

