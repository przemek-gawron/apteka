"""
Zadanie 2 (klasy) — kilka obiektów z jednej klasy

Z jednej klasy możesz zrobić wiele obiektów.
Każdy ma własne dane (swoją nazwę, swoją cenę).

Uruchom:
  python tests/zadania/klasy/02_kilka_obiektow.py
"""


class Lek:
    def __init__(self, nazwa: str, cena: float):
        self.nazwa = nazwa
        self.cena = cena

    def opis(self) -> str:
        return f"{self.nazwa} kosztuje {self.cena} zł"


# --- PRZYKŁAD ---
apap = Lek("Apap", 12.99)
zyrtec = Lek("Zyrtec", 16.90)
ibuprom= Lek("Ibuprom", 15.49)
print(apap.opis())
print(zyrtec.opis())
print(ibuprom.opis())

suma = apap.cena + ibuprom.cena + zyrtec.cena
print(f"{suma:.2f}")         # 45.38 (zawsze 2 miejsca)
# --- TWOJE ZADANIE ---
# 1. Utwórz trzeci obiekt: Ibuprom za 15.49
# 2. Wypisz opis wszystkich TRZECH leków (Apap, Zyrtec, Ibuprom)
# 3. Wypisz sumę cen: apap.cena + zyrtec.cena + ibuprom.cena
#
# Oczekiwany wynik (orientacyjnie):
#   Apap kosztuje 12.99 zł
#   Zyrtec kosztuje 16.9 zł
#   Ibuprom kosztuje 15.49 zł
#   45.38
#
# Podpowiedź: suma = apap.cena + zyrtec.cena + ibuprom.cena

# TODO: napisz tu swój kod
pass

