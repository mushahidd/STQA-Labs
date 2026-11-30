from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")
time.sleep(2)

user_by_id = driver.find_element(By.ID, "username")
print("1. Located username field by ID:", user_by_id.get_attribute("id"))

user_by_name = driver.find_element(By.NAME, "username")
print("2. Located username field by NAME:", user_by_name.get_attribute("name"))

user_by_css = driver.find_element(By.CSS_SELECTOR, "input#username")
print("3. Located username field by CSS_SELECTOR:", user_by_css.get_attribute("type"))

user_by_xpath = driver.find_element(By.XPATH, '//input[@id="username"]')
print("4. Located username field by XPATH:", user_by_xpath.tag_name)

driver.quit()

