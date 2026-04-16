from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

# WAITS:
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # 1. Open practice page:
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

    # 2. Clickthe "Start" button
    # Find elements by ID or CSS over XPATH when possible
    start_button = driver.find_element(By.CSS_SELECTOR, "#start button")
    start_button.click()

    # 3. New Wait
    # Create a 'wait' object that handles a timeout of 10 sec
    wait = WebDriverWait(driver, 10)

    # Wait UNTIL the element with id='finish' is visible
    finish_text_element = wait.until(   
        EC.visibility_of_element_located((By.ID, "finish"))
    )

    # 4. Verification
    print(f"Test Result: {finish_text_element.text}")

finally:
    driver.quit()