from playwright.sync_api import Page, expect

from pages import LoginPage

class DrugsPage:
    def __init__(self,page: Page):
        self.page=page
    def open_leki(self):
        self.page.get_by_role("link", name="Leki").click()
    def filter_category(self,kategoria):
        self.page.get_by_label("Kategoria").select_option(kategoria)
        self.page.get_by_role("button", name="Filtruj").click()


def test_filtr_kategorii(page: Page):
    loginpage=LoginPage(page)
    loginpage.goto()
    loginpage.login("kierownik", "kierownik123")
    drugspage=DrugsPage(page)
    drugspage.open_leki()
    drugspage.filter_category("Antybiotyki")
    expect(page.get_by_test_id("drug-row")).to_have_count(3)
  
