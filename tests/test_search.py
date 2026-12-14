from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from time import sleep
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait


def test_search():

    try:
        driver = webdriver.Chrome()
        wait = WebDriverWait.until(driver, 15)
        driver.get("https://youtube.com")

        element = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".ytSearchboxComponentInput")
            )
        )   
        sleep(3)

        element.send_keys("Selenium Python")
        element.send_keys(Keys.ENTER)
        sleep(3)
        wait.until(EC.url_contains("/results"))

        assert "/results" in driver.current_url
        sleep(3)


        print("Search test passed!")
    except:
        print("Search test not passe!")
    finally:
        driver.quit()