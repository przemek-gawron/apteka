"""
Zadanie 17 — powtórka (odejmowanie stanu)

Cel: metoda zmniejszająca stan + dwa printy.

Uruchom:
  python tests/zadania/klasy/17_powtorka_lekcja.py
"""


class LekMagazyn:
    def __init__(self, nazwa: str, stan: int):
        self.nazwa = nazwa
        self.stan = stan


    def wydaj(self,ile:int):
      self.stan=self.stan-ile
    # TODO: dopisz metode wydaj(self, ile: int)
    # Zmniejsza self.stan o ile (bez sprawdzania limitu)

sudafed=LekMagazyn("Sudafed",20)
print(sudafed.stan)
sudafed.wydaj(7)
print(sudafed.stan)
# --- ZADANIE ---
# 1. Dopisz metode wydaj
# 2. Utworz obiekt: Sudafed ze stanem 20
# 3. Wypisz sudafed.stan
# 4. Wywolaj sudafed.wydaj(7)
# 5. Wypisz sudafed.stan jeszcze raz
#
# Oczekiwany wynik:
#   20
#   13
#
# Przypomnienie:
#   self.stan = self.stan - ile
#   albo: self.stan -= ile

# TODO: swoj kod pod klasa
pass
