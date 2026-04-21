from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import Select
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/dropdown")

# Locate the dropdown element on the page
dropdown_element = driver.find_element(By.ID, "dropdown")

# Wrap the element in the Select class
select = Select(dropdown_element)

# Choose an option by its "visible text"
select.select_by_visible_text("Option 1")

# Give yourself a moment to see the change
time.sleep(2)

# Verification (Ensuring it actuallly picked Option 1)
selected_option = select.first_selected_option.text
print(f"The selected option is: {selected_option}")

driver.quit()