from playwright.sync_api import Page, expect

from pages import LoginPage


class DrugsPage:
    def __init__(self, page:Page):
        self.page=page
    def open_leki(self):
        self.page.get_by_role("link", name="Leki").click()
        self.page.get_by_role("link", name=" + Dodaj lek").click()

class DrugFormPage:
    def __init__(self, page: Page):
        self.page=page
    def fill_dane(self,nazwa,substacja,postać,dawka,kategoria,cena,data,stan, minimum):

        self.page.get_by_role("textbox", name="Nazwa handlowa *").fill(nazwa)
        self.page.get_by_role("textbox", name="Substancja czynna *").fill(substacja)
        self.page.get_by_label("Postać *").select_option(postać)
        self.page.get_by_role("textbox",name="Dawka *").fill(dawka)
        self.page.get_by_label("Kategoria *").select_option(kategoria)
        self.page.get_by_role("textbox", name="Cena [zł] *").fill(cena)
        self.page.get_by_label("Data ważności").fill(data)
        self.page.get_by_role("textbox",name="Stan magazynowy *").fill(stan)
        self.page.get_by_role("textbox",name="Stan minimalny *").fill(minimum)
        self.page.get_by_role("button",name="Dodaj lek").click()



def test_dodaj_lek(page: Page):
   loginpage=LoginPage(page)
   loginpage.goto()
   loginpage.login("kierownik", "kierownik123")
   drugspage=DrugsPage(page)
   drugspage.open_leki()
   drugformpage=DrugFormPage(page)
   drugformpage.fill_dane("No-Spa", "drotaweryna", "tabletki", "40 mg", "Układ pokarmowy", "14,99", "2030-12-31", "30", "10")
   expect(page.get_by_test_id("flash-success")).to_have_text("Dodano lek No-Spa.")
   expect(page.get_by_test_id("detail-price")).to_have_text("14,99 zł")
   
