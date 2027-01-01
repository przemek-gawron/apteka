"""
Zadanie 30 — dodanie leku do koszyka

LoginPage jest gotowy. Importuj go i uzyj.
Jedna klase piszesz sama: PosPage.

PosPage
  __init__(self, page)
  open(self)
      self.page.get_by_role("link", name="Kasa").click()
  add(self, lek_id)
      self.page.get_by_label("Lek", exact=True).select_option(lek_id)
      self.page.get_by_role("button", name="Dodaj do koszyka").click()

W tescie:
  1. LoginPage: goto(), login("kierownik", "kierownik123")
  2. Twoja PosPage: open(), add("1")
  3. expect: jeden wiersz koszyka
       expect(page.get_by_test_id("cart-row")).to_have_count(1)

Scenariusz pisz w funkcji test_dodaj_do_koszyka, nie w srodku klasy.

Uruchom:
  python -m pytest tests/zadania/klasy/30_dodaj_do_koszyka.py --headed
"""

from playwright.sync_api import Page, expect

from pages import LoginPage


# TODO: klasa PosPage


def test_dodaj_do_koszyka(page: Page):
    # TODO: login -> open() -> add("1") -> expect 1 wiersz
    pass
