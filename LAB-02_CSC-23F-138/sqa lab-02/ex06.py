from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_tables.asp")
time.sleep(2)

cell = driver.find_element(By.XPATH, '//table[@id="customers"]//tr[3]/td[2]')

print("Text of 2nd <td> in 3rd <tr>:", cell.text)

driver.quit()

