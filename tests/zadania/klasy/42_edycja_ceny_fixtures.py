"""
Zadanie 42 — własne fixtury (podobna trudność do 41)

Cel: ten sam styl co w 41, ale fixtury piszesz sam.
Nie używaj kierownik_page z tests/conftest.py.
Zostajemy przy zwykłym page i logowaniu przez formularz.

Scenariusz:
Zaloguj się jako kierownik, wejdź w Leki, otwórz Apap, zmień cenę na 13,49 i zapisz.

Uruchom:
  python -m pytest tests/zadania/klasy/42_edycja_ceny_fixtures.py -v
"""

from playwright.sync_api import Page, expect

from pages import LoginPage


# --- ZADANIE ---
# 1. Napisz klasę DrugsPage z metodą, która klika „Leki”,
#    wpisuje „Apap” w Szukaj i klika „Filtruj”.
# 2. Napisz klasę DrugDetails z metodą, która klika link „Apap”.
# 3. Napisz klasę EditDrug z metodą, która klika „Edytuj”,
#    wpisuje nową cenę i klika „Zapisz zmiany”.
# 4. Napisz 4 własne fixtury:
#    - login(page) — loguje kierownika i czeka na nagłówek „Pulpit”
#    - drugs_page — zwraca DrugsPage; argument ma wymusić wcześniejsze logowanie
#    - drug_details — zwraca DrugDetails; też po logowaniu
#    - edit_drug — zwraca EditDrug; też po logowaniu
# 5. W teście NIE twórz obiektów ręcznie (bez DrugsPage(page) itd.).
#    Weź gotowe obiekty z fixtur i wywołaj ich metody.
# 6. Sprawdzenia:
#    ✔ flash-success to „Zapisano zmiany: Apap.”
#    ✔ detail-price to „13,49 zł”
#
# Podpowiedź: nazwa argumentu fixtury mówi pytestowi, co ma odpalić najpierw.
# page = daj przeglądarkę. login = najpierw zaloguj, potem daj stronę.


def test_edycja_ceny(page: Page):
    # TODO: dopisz argumenty fixtur i kroki testu
    pass


# English vocabulary for this task
# fixture = fixtura
# login = logowanie
# edit = edytuj
# price = cena
# save = zapisz
# success message = komunikat sukcesu
# page object = klasa strony
# assertion = sprawdzenie w tescie
# expected result = oczekiwany wynik
# argument = argument
# return = zwroc
