"""
Zadanie 29 — powtórka (jak kasa i pulpit)

LoginPage jest gotowy. Importuj go i uzyj.
Jedna klase piszesz sama: MenuPage.
Lokator: link "Leki".

MenuPage
  __init__(self, page)
  open_leki(self)       # klika link "Leki"

W tescie:
  1. LoginPage: goto(), login("kierownik", "kierownik123")
  2. Twoja MenuPage: open_leki()
  3. expect: naglowek "Leki" ma byc widoczny

Scenariusz pisz w funkcji test_otworz_leki, nie w srodku klasy.
W klasie uzywaj self.page. W tescie przekazujesz page do MenuPage(page).

Uruchom:
  python -m pytest tests/zadania/klasy/29_otworz_leki.py --headed
"""

from playwright.sync_api import Page, expect

from pages import LoginPage


# TODO: klasa MenuPage
class MenuPage:
  def __init__(self, page: Page):
    self.page=page
  def open_leki(self):
    self.page.get_by_role("link", name="Leki").click()
         # klika link "Leki"




def test_open_leki(page: Page):
    # TODO: login -> open_leki() -> expect naglowek "Leki"
    pass
    login_page=LoginPage(page)
    login_page.goto()
    login_page.login("kierownik", "kierownik123")
    menu_page=MenuPage(page)
    menu_page.open_leki()
    expect(page.get_by_role("heading", name="Leki")).to_be_visible()