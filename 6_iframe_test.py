from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/iframe")

time.sleep(2)

# Cleanup block for pop-up
try:
    # Look for close button. Use CSS selector that targets specific class
    close_btn = driver.find_element(By.CSS_SELECTOR, ".tox-notification__dismiss")
    close_btn.click()
    print("Closed the pop-up")
except:
    # If button isn't there - ignore the error
    print("No pop-up found, continuing")


# Switch to the iframe using its ID
driver.switch_to.frame("mce_0_ifr")

# Now inside we can find the text box and type
text_box = driver.find_element(By.ID, "tinymce")
text_box.clear() # Clear existing text
text_box.send_keys("Hello from Selenium!")

# Switch back to main page
driver.switch_to.default_content()

# Verify by finding an element on the main page
header = driver.find_element(By.TAG_NAME, "h3").text
print(f"Main page header: {header}")

driver.quit()