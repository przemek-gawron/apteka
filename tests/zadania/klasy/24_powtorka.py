"""
Zadanie 24 — powtórka (trudniejsza)

Uruchom:
  python tests/zadania/klasy/24_powtorka.py
"""


class Lek:
    def __init__(self, nazwa: str, cena: float):
        self.nazwa = nazwa
        self.cena = cena


class Koszyk:
    def __init__(self):
        self.pozycje = []

    def dodaj(self,lek):
        self.pozycje.append(lek)

    def suma(self):
        suma=0
        for lek in self.pozycje:
            suma=suma + lek.cena
        return suma
koszyk=Koszyk()
koszyk.dodaj(Lek("Apap",12.99))
koszyk.dodaj(Lek("Ibuprom",15.49))

print(round(koszyk.suma(),2))
    # TODO: dopisz metody dodaj oraz suma


# --- ZADANIE ---
# 1. Dopisz metode dodaj — doklada lek do self.pozycje
# 2. Dopisz metode suma — zwraca sume cen wszystkich lekow w koszyku
# 3. Utworz pusty koszyk
# 4. Dodaj Lek("Apap", 12.99)
# 5. Dodaj Lek("Ibuprom", 15.49)
# 6. Wypisz round(koszyk.suma(), 2)
#
# Oczekiwany wynik:
#   28.48

# TODO: swoj kod
pass
