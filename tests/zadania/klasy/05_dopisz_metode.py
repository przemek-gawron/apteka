# """
# Zadanie 5 (klasy) — dopisz własną metodę

# Tu wolno zmodyfikować klasę Lek: dopisz brakującą metodę.
# Nie dodawaj przykładów poza swoim rozwiązaniem na dole.

# Uruchom:
#   python tests/zadania/klasy/05_dopisz_metode.py
# """


# class Lek:
#     def __init__(self, nazwa: str, cena: float):
#         self.nazwa = nazwa
#         self.cena = cena

#     def opis(self) -> str:
#         return f"{self.nazwa} kosztuje {self.cena} zł"

#     def przecen(self,procent):
#         nowa_cena = self.cena- (procent/100) * self.cena
#         self.cena= round(nowa_cena,2)


# apap=Lek("Apap", 12.99)
# print(apap.opis())
# apap.przecen(10)
# print(apap.opis())

    # TODO: dopisz metodę przecen(self, procent: float)
    # Ma obniżyć self.cena o podany procent.
    # Przykład działania (nie pisz tego w kodzie klasy — to tylko treść zadania):
    #   lek za 100 zł, przecen(10) → cena ma być 90.0


# --- TWOJE ZADANIE ---
# 1. Dopisz metodę przecen w klasie powyżej
# 2. Utwórz lek Apap za 12.99
# 3. Wypisz opis
# 4. Zrób przecenę o 10%
# 5. Wypisz opis ponownie (cena powinna być niższa)

# TODO: napisz tu swój kod (obiekty + print)
pass
