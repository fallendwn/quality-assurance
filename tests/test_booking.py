from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from random import randint
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

def test_booking():
    try:
        driver = webdriver.Chrome()
        wait = WebDriverWait.until(driver, 15)
        random_dep_ind = randint(0,6)
        random_dest_city = randint(0,6)
        driver.get("https://blazedemo.com")
        departure_city = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "select[name='fromPort']")))
        destination_city = wait.until(EC.element_to_be_clickable((By.XPATH, "//select[@name='toPort']")))
        
        dropdown_dep = Select(departure_city)
        dropdown_dep.select_by_index(random_dep_ind)
        sleep(1)

        dropdown_dest = Select(destination_city)
        dropdown_dest.select_by_index(random_dest_city)
        sleep(1)

        submit = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='submit']")))
        submit.send_keys(Keys.ENTER)
        sleep(1)
        choose_flight = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='submit']")))

        choose_flight.send_keys(Keys.ENTER)

        checkbox = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[id='rememberMe']")))
        sleep(1)
        checkbox.send_keys(Keys.ENTER)
        sleep(1)
        print("Test passed!")
    except:
        print("Test failed!")
    finally:
        print("fin")
        driver.quit()