from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")
time.sleep(2)

text_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')

print("Total text input elements found:", len(text_inputs))

for index, elem in enumerate(text_inputs, start=1):
    elem_id = elem.get_attribute("id")
    elem_name = elem.get_attribute("name")
    print(f"Input {index} -> id: '{elem_id}', name: '{elem_name}'")

driver.quit()
