"""
Zadanie 1 (klasy) — utworzenie obiektu na podstawie klasy

Klasa = przepis / szablon.
Obiekt = konkretna „rzecz” zbudowana według tego przepisu.

Przykład z życia apteki:
  klasa Lek  →  obiekt Apap, obiekt Ibuprom, obiekt Zyrtec

Uruchom:
  python tests/zadania/klasy/01_tworzenie_obiektu.py
"""


class Lek:
    """Prosta klasa: lek ma nazwę i cenę."""

    def __init__(self, nazwa: str, cena: float):
        # self = „ten konkretny obiekt”
        self.nazwa = nazwa
        self.cena = cena

    def opis(self) -> str:
        return f"{self.nazwa} kosztuje {self.cena} zł"



# --- PRZYKŁAD (już gotowy) ---
przyklad = Lek("Apap", 12.99)
print("Przykład:", przyklad.opis())
print("Nazwa obiektu:", przyklad.nazwa)


# --- TWOJE ZADANIE ---
# 1. Utwórz obiekt klasy Lek o nazwie „Ibuprom” i cenie 15.49
#    Podpowiedź: moj_lek = Lek("...", ...)
#
# 2. Wypisz na ekran wynik moj_lek.opis()
#
# 3. Wypisz osobno moj_lek.nazwa i moj_lek.cena
#
# Po poprawnym rozwiązaniu w terminalu powinno być coś w stylu:
#   Ibuprom kosztuje 15.49 zł
#   Ibuprom
#   15.49

# TODO: napisz tu swój kod
pass

class Lek:
  def __init__(self,nazwa,cena):
    self.nazwa=nazwa
    self.cena=cena

  def opis(self):
      return f"{self.nazwa}, kosztuje {self.cena} zł"

moj_lek=Lek("Ibuprom",15.49)
print(moj_lek.opis())
print(moj_lek.nazwa)
print(moj_lek.cena)
      
