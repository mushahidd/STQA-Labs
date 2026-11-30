from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://mushahidd.me")
time.sleep(2)
driver.get("http://github.com/mushahidd")
time.sleep(2)
driver.get("https://www.linkedin.com/in/mushahid19")
time.sleep(2)

driver.back()
time.sleep(1)
driver.back()
time.sleep(1)
print("Title: ", driver.title)

driver.forward()
time.sleep(1)
print("Title: ", driver.title)

driver.get("chrome://history")
time.sleep(2)

driver.quit()

