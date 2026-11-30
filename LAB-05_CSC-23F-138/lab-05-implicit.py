from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.implicitly_wait(10)
    driver.get("https://demoqa.com/dynamic-properties")

    start_enable = time.perf_counter()
    enable_btn = driver.find_element(By.ID, "enableAfter")
    elapsed_enable = time.perf_counter() - start_enable
    print(f"[Implicit Wait] Found 'enableAfter' in {elapsed_enable:.2f}s | "
          f"Text: '{enable_btn.text}' | Enabled right now: {enable_btn.is_enabled()}")

    start_visible = time.perf_counter()
    visible_btn = driver.find_element(By.ID, "visibleAfter")
    elapsed_visible = time.perf_counter() - start_visible
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", visible_btn)
    visible_btn.click()
    print(f"[Implicit Wait] Found & clicked 'visibleAfter' in {elapsed_visible:.2f}s | "
          f"Text: '{visible_btn.text}'")

finally:
    driver.quit()