"""
Zadanie 13 — magazyn leków (stan sztuk)

Uruchom:
  python tests/zadania/klasy/13_magazyn.py
"""


class LekMagazyn:
    def __init__(self, nazwa: str, stan: int):
        self.nazwa = nazwa
        self.stan = stan

    def przyjmij(self,ile):
      self.stan-self.stan +ile
    def wydaj(self, ile):
      self.stan=self.stan-ile
sudafed=LekMagazyn("Sudafed",3 )
print.sudafed.stan()
sudafed.przyjmij(50)
print(sudafed.stan())
sudafed.wydaj(10)
print(sudafed.stan)


    # TODO: dopisz przyjmij(self, ile: int)
    # Zwiększa self.stan o ile

    # TODO: dopisz wydaj(self, ile: int)
    # Zmniejsza self.stan o ile (na razie bez sprawdzania, czy starczy)


# --- ZADANIE ---
# 1. Dopisz przyjmij i wydaj
# 2. Utwórz Sudafed ze stanem 3
# 3. Wypisz stan
# 4. przyjmij(50)
# 5. Wypisz stan
# 6. wydaj(10)
# 7. Wypisz stan

# TODO: swój kod pod klasą
pass
