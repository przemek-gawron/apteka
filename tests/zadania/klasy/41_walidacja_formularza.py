from playwright.sync_api import Page, expect

from pages import LoginPage

class DrugsPage:
    def __init__(self,page:Page):
        self.page=page
    def add_drug(self):
        self.page.get_by_role("link", name="Leki").click()
        self.page.get_by_role("link", name="+ Dodaj lek").click()
class NewDrug:
    def __init__(self,page: Page):
        self.page=page
    def add_nothing(self):
        self.page.get_by_role("button", name="Dodaj lek").click()

    def newprice(self,cena):
        self.page.get_by_role("textbox",name="Cena [zł] *").fill(cena)
        self.page.get_by_role("button", name="Dodaj lek").click()


def test_walidacja_formularza(page: Page):
    loginpage=LoginPage(page)
    loginpage.goto()
    loginpage.login("kierownik", "kierownik123")
    drugspage=DrugsPage(page)
    drugspage.add_drug()
    newdrug=NewDrug(page)
    newdrug.add_nothing()
    newdrug.newprice("abc")
    expect(page.get_by_test_id("form-errors")).to_be_visible()
    expect(page.get_by_test_id("error-name")).to_have_text("Nazwa jest wymagana.")
    expect(page.get_by_test_id("error-price")).to_have_text("Niepoprawna cena (np. 12,50).")


# English vocabulary for this task
# validation = walidacja
# error message = komunikat bledu
# required field = pole wymagane
# empty form = pusty formularz
# invalid price = niepoprawna cena
# submit = wyslij formularz
# visible = widoczny
# page object = klasa strony
# assertion = sprawdzenie w tescie
# expected result = oczekiwany wynik
