from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://mushahidd.me")
time.sleep(3)

title1 = print("Title1: ", driver.title)

driver.refresh()
time.sleep(3)

title2 = print("Title2: ", driver.title)

if title1 == title2:
    print("Title is same after refresh")

driver.quit

