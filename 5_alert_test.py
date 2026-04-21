from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/javascript_alerts")

# Find the button that triggers a simple JS alert and click
driver.find_element(By.CSS_SELECTOR, "button[onclick='jsAlert()']").click()
time.sleep(4) # for visibility