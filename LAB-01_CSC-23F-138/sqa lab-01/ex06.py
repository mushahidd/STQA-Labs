from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://mushahidd.me")
driver.maximize_window()
time.sleep(2)

driver.get("http://github.com/mushahidd")
time.sleep(2)

print("Title1: ", driver.title)
print("Current URL: ", driver.current_url)

driver.back()
time.sleep(2)
print("Title2: ", driver.title)

driver.forward()
time.sleep(2)
print("Title3: ", driver.title)

driver.refresh()
print("Title4: ", driver.title)

driver.quit()

