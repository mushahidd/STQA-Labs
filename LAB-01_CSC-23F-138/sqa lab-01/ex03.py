from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://mushahidd.me")
time.sleep(3)
driver.get("http://github.com/mushahidd")
time.sleep(3)
driver.get("https://www.linkedin.com/in/mushahid19")
time.sleep(3)

driver.back()
time.sleep(2)
driver.back()
time.sleep(2)

print("Title: ", driver.title)

driver.forward()
time.sleep(2)

print("Title: ", driver.title)

driver.quit()

