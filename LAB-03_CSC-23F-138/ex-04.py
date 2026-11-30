from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/checkboxes")
time.sleep(2)

checkbox = driver.find_elements(By.CSS_SELECTOR, 'input[type="checkbox"]')[0]
initial_state = checkbox.is_selected()
print("Initial checkbox state:", initial_state)

checkbox.click()
time.sleep(1)
after_first_click = checkbox.is_selected()
print("State after 1st click:", after_first_click)
assert after_first_click != initial_state

checkbox.click()
time.sleep(1)
after_second_click = checkbox.is_selected()
print("State after 2nd click:", after_second_click)
assert after_second_click == initial_state

print("Verification Passed.")
driver.quit()