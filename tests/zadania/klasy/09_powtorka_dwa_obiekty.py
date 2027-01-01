"""
Zadanie 9 (powtórka) — dwa obiekty

Uruchom:
  python tests/zadania/klasy/09_powtorka_dwa_obiekty.py
"""


class Lek:
    def __init__(self, nazwa: str, cena: float):
        self.nazwa = nazwa
        self.cena = cena

    def opis(self) -> str:
        return f"{self.nazwa} kosztuje {self.cena} zł"


apap=Lek("Apap", 12.99)
zyrtec=Lek("Zyrtec", 16.90)
print(apap.opis())
print(zyrtec.opis())
print(round(apap.cena+zyrtec.cena,2 ))

# --- ZADANIE ---
# 1. Utwórz dwa obiekty: Apap 12.99 i Zyrtec 16.90
# 2. Wypisz opis() obu
# 3. Wypisz sumę ich cen (round(..., 2))

# TODO:
pass
