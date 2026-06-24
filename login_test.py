from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

def login_test():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

    try:
        print("Opening login page...")

        driver.get("https://the-internet.herokuapp.com/login")

        driver.find_element(By.ID, "username").send_keys("tomsmith")

        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

        print("Clicking login button...")

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        time.sleep(10)

        message = driver.find_element(By.ID, "flash").text

        if "You logged into a secure area!" in message:
            print("Login successful!")
        else:
            print("Login failed or message not found")

        input("Press Enter to close browser...")

    finally:
        driver.quit()

login_test()