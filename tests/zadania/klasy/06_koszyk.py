"""
Zadanie 6 (klasy) — koszyk z listą obiektów

Jedna klasa może trzymać wiele innych obiektów (lista).
To przygotowanie do Page Objectów: obiekt „strona” trzyma lokatory i metody.

Uruchom:
  python tests/zadania/klasy/06_koszyk.py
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

    def suma(self):
        suma_cen=0
        for lek in self.pozycje:
            suma_cen=suma_cen + lek.cena
        return suma_cen

    def ile(self):
         return len(self.pozycje)


koszyk=Koszyk()
koszyk.dodaj(Lek("Apap", 12.99))
koszyk.dodaj(Lek("Ibuprom", 15.49))
print(koszyk.ile())
print(round(koszyk.suma(),2))


      

    # TODO: dopisz metodę dodaj(self, lek)
    # Ma dodać lek do listy self.pozycje

    # TODO: dopisz metodę suma(self)
    # Ma zwrócić sumę cen wszystkich leków w self.pozycje

    # TODO: dopisz metodę ile(self)
    # Ma zwrócić liczbę pozycji w koszyku


# --- TWOJE ZADANIE ---
# 1. Dopisz brakujące metody w klasie Koszyk
# 2. Utwórz pusty koszyk
# 3. Dodaj Apap (12.99) i Ibuprom (15.49)
# 4. Wypisz ile() oraz sumę (z 2 miejscami po przecinku)

# TODO: napisz tu swój kod
pass
