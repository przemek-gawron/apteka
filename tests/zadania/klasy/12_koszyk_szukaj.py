"""
Zadanie 12 — koszyk: szukanie po nazwie

Uruchom:
  python tests/zadania/klasy/12_koszyk_szukaj.py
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

    def czy_jest(self,nazwa):
       for Lek in self.pozycje:
        if Lek in self.pozycje:
            return True
        else:
            return False

    # TODO: dopisz czy_jest(self, nazwa: str) -> bool
    # Zwraca True, jeśli w self.pozycje jest lek o takiej nazwie, inaczej False

koszyk=Koszyk()
koszyk.dodaj("Apap")
koszyk.dodaj("Zyrtec")
print(koszyk.czy_jest("Apap"))
print(koszyk.czy_jest("Ibuprom"))


# --- ZADANIE ---
# 1. Dopisz czy_jest
# 2. Koszyk: dodaj Apap i Zyrtec
# 3. Wypisz wynik czy_jest("Apap")
# 4. Wypisz wynik czy_jest("Ibuprom")

# TODO: swój kod pod klasą
pass
