"""
Zadanie 11 — koszyk: usuwanie pozycji

Uruchom:
  python tests/zadania/klasy/11_koszyk_usun.py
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
        razem = 0
        for lek in self.pozycje:
            razem = razem + lek.cena
        return razem

    def ile(self):
        return len(self.pozycje)

    def usun_ostatni(self):
        self.pozycje.pop()

koszyk=Koszyk()
koszyk.dodaj(Lek ("Apap", 12.99))
koszyk.dodaj(Lek("Ibuprom", 15.49))
print(koszyk.ile())
print(koszyk.suma())
print(koszyk.usun_ostatni())
print(koszyk.ile())
print(koszyk.suma())


    # TODO: dopisz usun_ostatni(self)
    # Ma usunąć ostatni lek z self.pozycje (podpowiedź: lista ma metodę .pop())


# --- ZADANIE ---
# 1. Dopisz usun_ostatni
# 2. Utwórz koszyk, dodaj Apap (12.99) i Ibuprom (15.49)
# 3. Wypisz ile() i sumę
# 4. Wywołaj usun_ostatni()
# 5. Wypisz ile() i sumę ponownie

# TODO: swój kod pod klasą
pass
