"""
Zadanie 27 — to samo co 26, inna strona

LoginPage jest gotowy. Importuj go i uzyj.
Jedna klase piszesz sama: MenuPage.
Lokator: link "Pulpit" (jak w tests/zadania/02_test_navigation.py).

MenuPage
  __init__(self, page)
  open_pulpit(self)     # klika link "Pulpit"

W tescie:
  1. LoginPage: goto(), login("kierownik", "kierownik123")
  2. Twoja MenuPage: open_pulpit()
  3. expect: naglowek "Pulpit" ma byc widoczny

Scenariusz pisz w funkcji test_otworz_pulpit, nie w srodku klasy.

Uruchom:
  python -m pytest tests/zadania/klasy/27_otworz_pulpit.py --headed
"""

from playwright.sync_api import Page, expect

from pages import LoginPage
from tests.pages import login_page

class MenuPage:
  def __init__(self, page: Page):
    self.page=page
  def open_pulpit(self):
    self.page.get_by_role("link",name="Pulpit").click()
 

def test_open_pulpit(page:Page):
  login_page=LoginPage(page)  
  login_page.goto()
  login_page.login("kierownik","kierownik123")
  menupage=MenuPage(page)
  menupage.open_pulpit()
  
  expect(page.get_by_role("heading", name="Pulpit")).to_be_visible()



# TODO: klasa MenuPage


def test_otworz_pulpit(page: Page):
    # TODO: login -> open_pulpit() -> expect naglowek "Pulpit"
    pass
