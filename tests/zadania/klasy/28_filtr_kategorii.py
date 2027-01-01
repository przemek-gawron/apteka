"""
Zadanie 28 — filtr kategorii

LoginPage jest gotowy. Importuj go i uzyj.
Jedna klase piszesz sama: DrugsPage.
Lokatory bierz z tests/zadania/04_test_filter_category.py.

DrugsPage
  __init__(self, page)
  open(self)                         # klika link "Leki"
  filter_category(self, kategoria)   # wybiera kategorie i klika "Filtruj"
                                     # select_option(kategoria)

W tescie:
  1. LoginPage: goto(), login("kierownik", "kierownik123")
  2. Twoja DrugsPage: open(), filter_category("Antybiotyki")
  3. expect: liczba wierszy drug-row to 3
       expect(page.get_by_test_id("drug-row")).to_have_count(3)

Scenariusz pisz w funkcji test_filtr_kategorii, nie w srodku klasy.

Uruchom:
  python -m pytest tests/zadania/klasy/28_filtr_kategorii.py --headed
"""

from playwright.sync_api import Page, expect

from pages import LoginPage

class DrugsPage:
  
  def __init__(self, page: Page):
    self.page=page
  def open_leki(self):
      self.page.get_by_role("link", name="Leki").click()
  def filter_category(self, kategoria: str):
    self.page.get_by_label("Kategoria").select_option(kategoria)
    self.page.get_by_role("button", name="Filtruj").click()
    



# TODO: klasa DrugsPage


def test_filtr_kategorii(page: Page):
    # TODO: login -> open() -> filter_category("Antybiotyki") -> expect 3 wiersze
    pass
    login_page=LoginPage(page)
    login_page.goto()
    drugs_page=DrugsPage(page)
    drugs_page.open_leki()
    drugs_page.filter_category("Antybiotyki")
    expect(page.get_by_test_id("drug-row")).to_have_count(3)

