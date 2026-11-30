from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")

fname = driver.find_element(By.ID, "firstName")
fname.clear()
fname.send_keys("John")

lname = driver.find_element(By.ID, "lastName")
lname.clear()
lname.send_keys("Doe")

email = driver.find_element(By.ID, "userEmail")
email.clear()
email.send_keys("john.doe@example.com")

gender = driver.find_element(By.ID, "gender-radio-1")
gender.click()

number = driver.find_element(By.ID, "userNumber")
number.clear()
number.send_keys("1234567890")

male_radio = driver.find_element(By.ID, "gender-radio-1")
print("First Name entered:", fname.get_attribute("value"))
print("Last Name entered:", lname.get_attribute("value"))
print("Email entered:", email.get_attribute("value"))
print("Gender selected:", male_radio.is_selected())
print("Number entered:", number.get_attribute("value"))

driver.quit()

