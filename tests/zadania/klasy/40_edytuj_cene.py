from playwright.sync_api import Page, expect

from pages import LoginPage

class DrugsPage:
    def __init__(self,page: Page):
       self.page=page
    def open_leki(self,nazwa):
       self.page.get_by_role("link", name="Leki").click()
       self.page.get_by_role("searchbox",name="Szukaj").fill(nazwa)
       self.page.get_by_role("button",name="Filtruj").click()

class DrugApap:
    def __init__(self, page:Page):
        self.page=page
    def wybierz_apap(self):
        self.page.get_by_role("link",name="Apap").click()
class EditApap:
    def __init__(self,page:Page):
       self.page=page
    def edytuj_cene(self,cena):
       self.page.get_by_role("link",name="Edytuj").click()
       self.page.get_by_role("textbox",name="Cena [zł] *").fill(cena)
       self.page.get_by_role("button",name="Zapisz zmiany").click()

        

def test_edytuj_cene(page: Page):
    loginpage=LoginPage(page)
    loginpage.goto()
    loginpage.login("kierownik","kierownik123")
    drugspage=DrugsPage(page)
    drugspage.open_leki("Apap")
    drugapap=DrugApap(page)
    drugapap.wybierz_apap()
    editapap=EditApap(page)
    editapap.edytuj_cene("13,49")
    expect(page.get_by_test_id("flash-success")).to_have_text("Zapisano zmiany: Apap.")
    expect(page.get_by_test_id("detail-price")).to_have_text("13,49 zł")
   

# English vocabulary for this task
# edit = edytuj
# price = cena
# save = zapisz
# success message = komunikat sukcesu
# locator = lokator
# assertion = sprawdzenie w tescie
# page object = klasa strony
# click = kliknij
# fill = wpisz
# expected result = oczekiwany wynik
