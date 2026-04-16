from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    driver.get("https://the-internet.herokuapp.com/login")

    # 1. Wait for username field to be ready
    wait = WebDriverWait(driver, 10)
    username_field = wait.until(EC.presence_of_element_located((By.ID, "username")))

    # 2. Perform actions
    username_field.send_keys("tomsmith")

    # 2.1 User password 
    password_field = wait.until(EC.presence_of_element_located((By.NAME, "password")))
    password_field.send_keys("SuperSecretPassword!")

    # 2.2 Login Button Click
    login_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.radius")))
    login_button.click()

    # 3. Verify sucess - wait for flash message
    success_msg = wait.until(EC.visibility_of_element_located((By.ID, "flash")))
    print(f"Login Status: {success_msg.text}")

finally:
    import time 
    time.sleep(4)
    driver.quit()
