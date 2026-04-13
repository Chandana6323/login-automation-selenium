from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))


driver.get("https://the-internet.herokuapp.com/login")


driver.maximize_window()

time.sleep(2)


driver.find_element(By.ID, "username").send_keys("tomsmith")


driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")


driver.find_element(By.TAG_NAME, "button").click()

time.sleep(3)

message = driver.find_element(By.ID, "flash").text

if "logged into a secure area" in message:
    print("✅ Test Passed")
else:
    print("❌ Test Failed")


driver.quit()