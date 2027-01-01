"""
Zadanie 18 — powtórka (nieco trudniejsza)

Uruchom:
  python tests/zadania/klasy/18_powtorka_lekcja.py
"""


class LekMagazyn:
    def __init__(self, nazwa: str, stan: int):
        self.nazwa = nazwa
        self.stan = stan

    def wydaj(self, ile: int):
        if ile>self.stan:
           print(f"{self.nazwa}: za mało (stan: {self.stan})")
        else:
          self.stan=self.stan-ile

apap=LekMagazyn("Apap",4)
apap.wydaj(10)
print(apap.stan)
apap.wydaj(3)
print(apap.stan)

# --- ZADANIE ---
# 1. Dopisz metode wydaj:
#    - jesli ile > stan: wypisz komunikat
#      "Apap: za malo (stan: 4)" (uzyj nazwy i stanu obiektu)
#      i NIE zmieniaj stanu
#    - w przeciwnym razie odejmij ile od stanu
# 2. Utworz obiekt: Apap ze stanem 4
# 3. Wywolaj apap.wydaj(10)
# 4. Wypisz apap.stan
# 5. Wywolaj apap.wydaj(3)
# 6. Wypisz apap.stan
#
# Oczekiwany wynik:
#   Apap: za malo (stan: 4)
#   4
#   1

# TODO: swoj kod
pass
