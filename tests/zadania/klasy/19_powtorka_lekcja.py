"""
Zadanie 19 — ostatnia powtórka

Uruchom:
  python tests/zadania/klasy/19_powtorka_lekcja.py
"""


class Lek:
    def __init__(self, nazwa: str, cena: float):
        self.nazwa = nazwa
        self.cena = cena


class Koszyk:
    def __init__(self):
        self.pozycje = []

    def dodaj(self, lek):
        self.pozycje.append(lek)
    def ile(self):
        return len(self.pozycje)

koszyk=Koszyk()
apap=Lek("Apap",12.99)
koszyk.dodaj(apap)
ibuprom=Lek("Ibuprom",15.49)
koszyk.dodaj(ibuprom)
print(koszyk.ile())


    # TODO: dopisz metody dodaj oraz ile


# --- ZADANIE ---
# 1. Dopisz metode dodaj — doklada lek do self.pozycje
# 2. Dopisz metode ile — zwraca liczbe pozycji w koszyku
# 3. Utworz pusty koszyk
# 4. Dodaj Lek("Apap", 12.99)
# 5. Dodaj Lek("Ibuprom", 15.49)
# 6. Wypisz wynik koszyk.ile()
#
# Oczekiwany wynik:
#   2

# TODO: swoj kod
pass
