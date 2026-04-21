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
time.sleep(3) # for visibility

# Switch focus from the page to the Alert
alert = driver.switch_to.alert

# Print the text inside the alert to verify
print(f"Alert text: {alert.text}")

# Accept the alert - click OK
alert.accept()

# Verify
result = driver.find_element(By.ID, "result").text
print(f"Result message: {result}")

driver.quit()