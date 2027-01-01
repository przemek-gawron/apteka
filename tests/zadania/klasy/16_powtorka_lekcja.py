"""
Zadanie 16 — powtórka (podobne do 15)

Cel: jeszcze raz metoda zmieniająca stan obiektu.

Uruchom:
  python tests/zadania/klasy/16_powtorka_lekcja.py
"""


class LekMagazyn:
    def __init__(self, nazwa: str, stan: int):
        self.nazwa = nazwa
        self.stan = stan

    def przyjmij(self,ile: int):
        self.stan=self.stan+ile

ibuprom=LekMagazyn("Ibuprom", 10)
print(ibuprom.stan)
ibuprom.przyjmij(5)
print(ibuprom.stan)

    # TODO: dopisz metode przyjmij(self, ile: int)
    # Zwiększa self.stan o ile


# --- ZADANIE ---
# 1. Dopisz metode przyjmij
# 2. Utworz obiekt: Ibuprom ze stanem 10
# 3. Wypisz ibuprom.stan
# 4. Wywolaj ibuprom.przyjmij(5)
# 5. Wypisz ibuprom.stan jeszcze raz
#
# Oczekiwany wynik:
#   10
#   15
#
# Przypomnienie:
#   self.stan = self.stan + ile
#   albo: self.stan += ile

# TODO: swoj kod pod klasa
pass
