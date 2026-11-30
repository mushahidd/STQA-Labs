from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

male_radio = driver.find_element(By.ID, "gender-radio-1")
female_radio = driver.find_element(By.ID, "gender-radio-2")
other_radio = driver.find_element(By.ID, "gender-radio-3")

male_label = driver.find_element(By.CSS_SELECTOR, 'label[for="gender-radio-1"]')
female_label = driver.find_element(By.CSS_SELECTOR, 'label[for="gender-radio-2"]')

driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", male_label)

male_label.click()
time.sleep(1)

print("After selecting Male:")
print("Male:", male_radio.is_selected())
print("Female:", female_radio.is_selected())
print("Other:", other_radio.is_selected())

female_label.click()
time.sleep(1)

print("\nAfter selecting Female:")
print("Male:", male_radio.is_selected())
print("Female:", female_radio.is_selected())
print("Other:", other_radio.is_selected())

if female_radio.is_selected() and not male_radio.is_selected() and not other_radio.is_selected():
    print("\nVerification Passed!")
else:
    print("\nVerification Failed!")

driver.quit()