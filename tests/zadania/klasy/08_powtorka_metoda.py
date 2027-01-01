"""
Zadanie 8 (powtórka) — wywołanie metody

Uruchom:
  python tests/zadania/klasy/08_powtorka_metoda.py
"""


class Lek:
    def __init__(self, nazwa: str, cena: float):
        self.nazwa = nazwa
        self.cena = cena

    def opis(self) -> str:
        return f"{self.nazwa} kosztuje {self.cena} zł"

ibuprom=Lek("Ibuprom", 15.49)
print(ibuprom.opis())


# --- ZADANIE ---
# 1. Utwórz Lek("Ibuprom", 15.49)
# 2. Wypisz wynik metody opis()
#    Uwaga: to wywołanie z nawiasami: lek.opis()
#    NIE pisz: lek.opis = ...

# TODO:
pass
