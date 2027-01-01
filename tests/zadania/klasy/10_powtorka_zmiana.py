"""
Zadanie 10 (powtórka) — zmiana atrybutu przez metodę

Uruchom:
  python tests/zadania/klasy/10_powtorka_zmiana.py
"""


class Lek:
    def __init__(self, nazwa: str, cena: float):
        self.nazwa = nazwa
        self.cena = cena

    def opis(self) -> str:
        return f"{self.nazwa} kosztuje {self.cena} zł"

    def zmien_cene(self, nowa_cena: float):
        self.cena = nowa_cena

apap=Lek("Apap", 12.99)
print(apap.opis())
apap.zmien_cene(10)
print(apap.opis())


# --- ZADANIE ---
# 1. Utwórz Lek("Apap", 12.99)
# 2. Wypisz opis()
# 3. Wywołaj zmien_cene(10.00)
# 4. Wypisz opis() jeszcze raz

# TODO:
pass
