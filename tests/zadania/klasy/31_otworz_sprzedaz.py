from playwright.sync_api import Page, expect

from pages import LoginPage
from tests.pages import login_page


def test_otworz_sprzedaz(page: Page):
    pass

class MenuPage:
    def __init__(self, page: Page):
      self.page=page
    def open_sprzedaz(self):
     self.page.get_by_role("link", name="Sprzedaż", exact=True).click()

def test_open_sprzedaz(page: Page):
  login_page=LoginPage(page)
  login_page.goto()
  login_page.login("kierownik", "kierownik123")
  menu_page=MenuPage(page)
  menu_page.open_sprzedaz()
  expect(page.get_by_role("heading", name="Historia sprzedaży")).to_be_visible()