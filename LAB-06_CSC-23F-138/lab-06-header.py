from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.python.org")
    time.sleep(2)

    header = driver.find_element(By.TAG_NAME, "header")
    filename = "python_header_screenshot.png"
    header.screenshot(filename)
    print(f"Saved header element screenshot: {filename}")
finally:
    driver.quit()