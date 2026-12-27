from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class HomePage:

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get("https://blazedemo.com")

    def select_departure(self, city):
        element = self.driver.find_element(By.NAME, "fromPort")
        Select(element).select_by_visible_text(city)

    def select_destination(self, city):
        element = self.driver.find_element(By.NAME, "toPort")
        Select(element).select_by_visible_text(city)

    def find_flights(self):
        self.driver.find_element(
            By.CSS_SELECTOR, "input[type='submit']"
        ).click()


class FlightsPage:

    def __init__(self, driver):
        self.driver = driver

    def choose_flight(self):
        self.driver.find_element(
            By.CSS_SELECTOR, "input[value='Choose This Flight']"
        ).click()


class PurchasePage:

    def __init__(self, driver):
        self.driver = driver

    def fill_form(self, name, address, city, state, zip_code, card):
        self.driver.find_element(By.ID, "inputName").send_keys(name)
        self.driver.find_element(By.ID, "address").send_keys(address)
        self.driver.find_element(By.ID, "city").send_keys(city)
        self.driver.find_element(By.ID, "state").send_keys(state)
        self.driver.find_element(By.ID, "zipCode").send_keys(zip_code)
        self.driver.find_element(By.ID, "creditCardNumber").send_keys(card)
        self.driver.find_element(By.ID, "nameOnCard").send_keys(name)

    def purchase(self):
        self.driver.find_element(
            By.CSS_SELECTOR, "input[value='Purchase Flight']"
        ).click()


class ConfirmationPage:

    def __init__(self, driver):
        self.driver = driver

    def is_successful(self):
        message = self.driver.find_element(By.TAG_NAME, "h1").text

        return message == "Thank you for your purchase today!"