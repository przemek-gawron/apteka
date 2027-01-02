import pytest
from playwright.sync_api import Page, expect

from pages import LoginPage


class DrugsPage:
    def __init__(self, page: Page):
        self.page = page

    def add_drug(self):
        self.page.get_by_role("link", name="Leki").click()
        self.page.get_by_role("link", name="+ Dodaj lek").click()


class NewDrug:
    def __init__(self, page: Page):
        self.page = page

    def add_nothing(self):
        self.page.get_by_role("button", name="Dodaj lek").click()

    def newprice(self, cena):
        self.page.get_by_role("textbox", name="Cena [zł] *").fill(cena)
        self.page.get_by_role("button", name="Dodaj lek").click()


@pytest.fixture
def login(page: Page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("kierownik", "kierownik123")
    expect(page.get_by_role("heading", name="Pulpit")).to_be_visible()
    return page


@pytest.fixture
def drugs_page(page: Page):
    return DrugsPage(page)


@pytest.fixture
def new_drug(page: Page):
    return NewDrug(page)


def test_walidacja_formularza(
    page: Page, login: Page, drugs_page: DrugsPage, new_drug: NewDrug
):
    drugs_page.add_drug()
    new_drug.add_nothing()
    new_drug.newprice("abc")
    expect(page.get_by_test_id("form-errors")).to_be_visible()
    expect(page.get_by_test_id("error-name")).to_have_text("Nazwa jest wymagana.")
    expect(page.get_by_test_id("error-price")).to_have_text(
        "Niepoprawna cena (np. 12,50)."
    )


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
