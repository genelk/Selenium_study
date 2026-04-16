from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# 1. Setup the Chrome Driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # 2. Open a website
    driver.get("https://www.bing.com")

    # 3. Maximize the window (BP for consistent element finding)
    driver.maximize_window()

    # 4. Find the Search Box ('q' for google)
    search_box = driver.find_element(By.NAME, "q")

    # 5. Type and press Enter
    search_box.send_keys("Selenium Python Automation")
    search_box.send_keys(Keys.RETURN)

    # 6. Pause for a moment to see the results
    time.sleep(3)

finally:
    # 7. Close the browser
    driver.quit()