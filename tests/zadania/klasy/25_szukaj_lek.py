"""
Zadanie 25 — wyszukiwanie leku

LoginPage jest gotowy. Importuj go i uzyj.
Jedna klase piszesz sama: DrugsPage.
Lokatory bierz z tests/zadania/03_test_search.py.

DrugsPage
  __init__(self, page)
  open(self)            # klika link "Leki"
  search(self, tekst)   # wpisuje tekst w "Szukaj" i klika "Filtruj"

W tescie:
  1. LoginPage: goto(), login("kierownik", "kierownik123")
  2. Twoja DrugsPage: open(), search("para")
  3. expect na page:
       drugs-count  ->  "Znaleziono: 3"

Uruchom:
  python -m pytest tests/zadania/klasy/25_szukaj_lek.py --headed
"""

from playwright.sync_api import Page, expect

from pages import LoginPage



# TODO: klasa DrugsPage

class DrugsPage:
    def __init__(self, page: Page):
      self.page = page 
    def open(self):
      self.page.get_by_role("link", name="Leki").click()
    def search(self,text: str):  
      self.page.get_by_role("searchbox", name="Szukaj").fill(text)
      self.page.get_by_role("button", name="Filtruj").click()


def test_szukaj_lek(page: Page):
    # TODO: login -> open -> search("para") -> expect

    login_page=LoginPage(page)
    login_page.goto()
    login_page.login("kierownik","kierownik123")
    drugs_page=DrugsPage(page)
    drugs_page.open()
    drugs_page.search("para")
    expect(page.get_by_test_id("drug-row")).to_have_count(3)
