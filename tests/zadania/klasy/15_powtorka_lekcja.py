"""
Zadanie 15 — powtórka po przerwie

Cel: przypomnieć obiekt, metodę i zmianę stanu.
Bez gotowego rozwiązania — napisz sam.

Uruchom:
  python tests/zadania/klasy/15_powtorka_lekcja.py
"""


class Lek:
    def __init__(self, nazwa: str, cena: float):
        self.nazwa = nazwa
        self.cena = cena
    def przecena(self,nowa_cena:float):
        self.cena=nowa_cena

apap=Lek("Apap", 12.99)
print(apap.cena)
apap.przecena(9.99)
print(apap.cena)



    # TODO: dopisz metode przecena(self, nowa_cena: float)
    # Ustawia self.cena na nowa_cena


# --- ZADANIE ---
# 1. Dopisz metode przecena
# 2. Utworz obiekt: Apap za 12.99
# 3. Wypisz apap.cena
# 4. Wywolaj apap.przecena(9.99)
# 5. Wypisz apap.cena jeszcze raz
#
# Oczekiwany wynik w terminalu:
#   12.99
#   9.99
#
# Przypomnienie:
#   - metody wywolujesz na OBIEKCIE (apap), nie na klasie Lek
#   - cena to atrybut → print(apap.cena) BEZ nawiasow
#   - przecena to metoda → apap.przecena(9.99) Z nawiasami

# TODO: swoj kod pod klasa
pass
