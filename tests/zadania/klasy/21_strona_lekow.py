"""
Zadanie 21 — mini Page Object: lista lekow

Wzorzec jak DrugsPage: strona trzyma dane i metode szukaj.

Uruchom:
  python tests/zadania/klasy/21_strona_lekow.py
"""


class DrugsPage:
    def __init__(self):
        self.leki = ["Apap", "Ibuprom", "Sudafed", "Zyrtec"]
        self.wyniki = []
    def szukaj(self,tekst):
        for lek in self.leki:
          if tekst in lek:
            self.wyniki.append(lek)

drugs_page=DrugsPage()
drugs_page.szukaj("ap")
print(drugs_page.wyniki)

    # TODO: dopisz metode szukaj


# --- ZADANIE ---
# 1. Dopisz metode szukaj(self, tekst)
#    — do self.wyniki wrzuc tylko te leki z self.leki,
#      ktorych nazwa zawiera tekst (np. "ap" znajdzie "Apap")
#    — porownuj bez rozrozniania wielkosci liter
# 2. Utworz obiekt DrugsPage
# 3. Wywolaj szukaj("ap")
# 4. Wypisz page.wyniki
#
# Oczekiwany wynik:
#   ['Apap']

# TODO: swoj kod
pass
