from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://w3schools.com/html/html_tables.asp")

time.sleep(5)

driver.get("https://chat.openai.com/")
time.sleep(5)

driver.back()
time.sleep(5)

driver.forward()
time.sleep(5)

print("page title is: " + driver.title)