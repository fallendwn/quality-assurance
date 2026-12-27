from selenium import webdriver
from pages import HomePage, FlightsPage, PurchasePage, ConfirmationPage


def test_booking():

    driver = webdriver.Chrome()
    driver.implicitly_wait(10)

    try:
        home = HomePage(driver)
        flights = FlightsPage(driver)
        purchase = PurchasePage(driver)
        confirmation = ConfirmationPage(driver)

        home.open()
        home.select_departure("Paris")
        home.select_destination("London")
        home.find_flights()

        flights.choose_flight()

        purchase.fill_form(
            "Denis Li",
            "Some street",
            "Astana",
            "Astana",
            "010000",
            "4111111111111111"
        )

        purchase.purchase()

        assert confirmation.is_successful()

        print("Test passed!")

    finally:
        driver.quit()


test_booking()
