"""
Zadanie 22 — prosta powtórka

Uruchom:
  python tests/zadania/klasy/22_powtorka.py
"""


class Lek:
    def __init__(self, nazwa: str, cena: float):
        self.nazwa = nazwa
        self.cena = cena

    def przecena (self, nowa_cena_):
        self.cena=nowa_cena_


apap=Lek("Apap", 12.99)
print(apap.cena)
apap.przecena(9.50)
print(apap.cena)

    # TODO: dopisz metode przecena(self, nowa_cena)


# --- ZADANIE ---
# 1. Dopisz metode przecena — ustawia self.cena na nowa_cena
# 2. Utworz obiekt: Apap za 12.99
# 3. Wypisz apap.cena
# 4. Wywolaj apap.przecena(9.50)
# 5. Wypisz apap.cena jeszcze raz
#
# Oczekiwany wynik:
#   12.99
#   9.5

# TODO: swoj kod
pass
