"""
Zadanie 26 — rozgrzewka: jedna klasa, jedna metoda

LoginPage jest gotowy. Importuj go i uzyj.
Jedna klase piszesz sama: MenuPage.
Lokator bierz z tests/zadania/02_test_navigation.py (link "Kasa").

MenuPage
  __init__(self, page)
  open_kasa(self)       # klika link "Kasa"

W tescie:
  1. LoginPage: goto(), login("kierownik", "kierownik123")
  2. Twoja MenuPage: open_kasa()
  3. expect na page:
       naglowek "Kasa" ma byc widoczny
       expect(...).to_be_visible()

Uruchom:
  python -m pytest tests/zadania/klasy/26_otworz_kase.py --headed
"""

from playwright.sync_api import Page, expect

from pages import LoginPage


class MenuPage:
    def __init__(self, page: Page):
        self.page = page

    def otworz_kase(self):
        self.page.get_by_role("link", name="Kasa").click()


def test_otworz_kase(page: Page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("kierownik", "kierownik123")

    menu_page = MenuPage(page)
    menu_page.otworz_kase()

    expect(page.get_by_role("heading", name="Kasa")).to_be_visible()
