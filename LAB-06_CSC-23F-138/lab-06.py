from selenium import webdriver
import time

websites = [
    ("google", "https://www.google.com"),
    ("wikipedia", "https://www.wikipedia.org"),
    ("python", "https://www.python.org"),
]

driver = webdriver.Chrome()

try:
    for name, url in websites:
        driver.get(url)
        time.sleep(2)
        filename = f"screenshot_{name}.png"
        driver.save_screenshot(filename)
        print(f"Saved browser screenshot: {filename} (Title: {driver.title})")
finally:
    driver.quit()