"""
Zadanie 23 — powtórka (nieco trudniejsza)

Uruchom:
  python tests/zadania/klasy/23_powtorka.py
"""


class LekMagazyn:
    def __init__(self, nazwa: str, stan: int):
        self.nazwa = nazwa
        self.stan = stan

    def wydaj(self,ile):
      if ile > self.stan:
        print(f"{self.nazwa}: za mało (stan: {self.stan})")
      else:
        self.stan=self.stan-ile
sudafed=LekMagazyn("Sudafed", 5)
sudafed.wydaj(8)
print(sudafed.stan)
sudafed.wydaj(2)
print(sudafed.stan)



    # TODO: dopisz metode wydaj(self, ile)


# --- ZADANIE ---
# 1. Dopisz metode wydaj:
#    - jesli ile > stan: wypisz komunikat
#      "Sudafed: za malo (stan: 5)" (uzyj nazwy i stanu obiektu)
#      i NIE zmieniaj stanu
#    - w przeciwnym razie odejmij ile od stanu
# 2. Utworz obiekt: Sudafed ze stanem 5
# 3. Wywolaj sudafed.wydaj(8)
# 4. Wypisz sudafed.stan
# 5. Wywolaj sudafed.wydaj(2)
# 6. Wypisz sudafed.stan
#
# Oczekiwany wynik:
#   Sudafed: za malo (stan: 5)
#   5
#   3

# TODO: swoj kod
pass
