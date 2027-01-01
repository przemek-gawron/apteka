"""
Zadanie 7 (powtórka) — sam obiekt

Uruchom:
  python tests/zadania/klasy/07_powtorka_obiekt.py
"""


class Lek:
    def __init__(self, nazwa: str, cena: float):
        self.nazwa = nazwa
        self.cena = cena

apap=Lek("Apap", 12.99)
print(apap.nazwa)
print(apap.cena)

# --- ZADANIE ---
# 1. Utwórz obiekt Lek: nazwa "Apap", cena 12.99
# 2. Wypisz lek.nazwa
# 3. Wypisz lek.cena
#
# Pamiętaj: kod PISZ POD klasą (bez wcięcia jak w metodach).

# TODO:
pass
