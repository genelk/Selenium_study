from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    wait = WebDriverWait(driver, 10)

    # 1. Use CSS Selector to find FIRST checkbox input
    # IN CSS 'form#checkboxes input:first-child'
    checkbox1 = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='checkbox']:nth-of-type(1)")))

    # 2. The logic - Click checkbox 1 if empty
    if not checkbox1.is_selected():
        print("Checkbox 1 is not selected. Clicking it now...")
        checkbox1.click()
    else:
        print("VCheckbox 1 is already selected!")
    
    # 3. Verification
    if checkbox1.is_selected():
        print("Verification: Checkbox 1 is now CHECKED.")

    # 2.1 The logic - Click checkbox 2 if not empty
    checkbox2 = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='checkbox']:nth-of-type(2)")))

    if checkbox2.is_selected():
        print("Checkbox 2 is selected. Clicking it now...")
        checkbox2.click()
    else:
        print("Checkbox 2 is unselected!")


    # # 2.2 Cleaner way
    # checkboxes = driver.find_elements(By.CSS_SELECTOR, "#checkboxes input")

    # for i, box in enumerate(checkboxes):
    #     if i == 0: # First box
    #         if not box.is_selected(): box.click()
    #     if i == 1: # Second box
    #         if box.is_selected(): box.click()


    # 3. Verification
    if not checkbox2.is_selected():
        print("Verification: Checkbox 2 is now UNCHECKED.")

finally:
    import time
    time.sleep(4)
    driver.quit()