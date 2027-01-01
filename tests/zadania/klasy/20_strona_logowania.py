"""
Zadanie 20 — mini Page Object (bez przeglądarki)

W Etapie 2 klasa „strona” trzyma akcje (metody).
Tu ćwiczysz ten sam wzorzec na zwykłych zmiennych.

Uruchom:
  python tests/zadania/klasy/20_strona_logowania.py
"""


class LoginPage:
    def __init__(self):
        self.login = ""
        self.haslo = ""
        self.zalogowany = False

    def wypelnij(self,login,haslo):
        self.login=login
        self.haslo=haslo
    def zaloguj(self):
        if self.login=="farmaceuta"and self.haslo=="test123":
          self.zalogowany=True
        else:
          self.zalogowany=False
          
login_page=LoginPage()
login_page.wypelnij("farmaceuta", "test123")
login_page.zaloguj()
print(login_page.zalogowany)


    # TODO: dopisz metody wypelnij oraz zaloguj


# --- ZADANIE ---
# 1. Dopisz metode wypelnij(self, login, haslo)
#    — zapisuje login i haslo w atrybutach obiektu
# 2. Dopisz metode zaloguj(self)
#    — jesli login == "farmaceuta" i haslo == "test123":
#         ustaw self.zalogowany = True
#      w przeciwnym razie zostaw False
# 3. Utworz obiekt LoginPage
# 4. Wywolaj wypelnij("farmaceuta", "test123")
# 5. Wywolaj zaloguj()
# 6. Wypisz page.zalogowany
#
# Oczekiwany wynik:
#   True

# TODO: swoj kod
pass
