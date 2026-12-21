from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from time import sleep
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

def test_login():
    try:
        driver = webdriver.Chrome()
        wait = WebDriverWait.until(driver, 15)
        driver.get("https://the-internet.herokuapp.com/login")
        username = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#username"))) 
        password = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#password")))
        username.send_keys("tomsmith")
        sleep(1)
        password.send_keys("SuperSecretPassword!")
        sleep(2)
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))

        login_button.send_keys(Keys.ENTER)
        sleep(3)
        wait.until(EC.url_contains("/secure"))

        logout_button = wait.until(EC.element_to_be_clicable((By.CSS_SELECTOR, ".button.secondary.radius")))
        logout_button.send_keys(Keys.ENTER)
        sleep(3)
        assert "/login" in driver.current_url

        print("Login test passed!")
    except:
        print("Login test failed!")
    finally:
        print('fin')
        driver.quit()