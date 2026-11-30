from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    start_enable = time.perf_counter()
    enable_btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    elapsed_enable = time.perf_counter() - start_enable
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", enable_btn)
    enable_btn.click()
    print(f"[Explicit Wait] 'enableAfter' became clickable & clicked in {elapsed_enable:.2f}s | "
          f"Text: '{enable_btn.text}'")

    start_color = time.perf_counter()
    color_btn = wait.until(EC.element_to_be_clickable((By.ID, "colorChange")))
    elapsed_color = time.perf_counter() - start_color
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", color_btn)
    color_btn.click()
    print(f"[Explicit Wait] 'colorChange' located & clicked in {elapsed_color:.2f}s | "
          f"Text: '{color_btn.text}' | Class: '{color_btn.get_attribute('class')}'")

    start_visible = time.perf_counter()
    visible_btn = wait.until(EC.element_to_be_clickable((By.ID, "visibleAfter")))
    elapsed_visible = time.perf_counter() - start_visible
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", visible_btn)
    visible_btn.click()
    print(f"[Explicit Wait] 'visibleAfter' became visible & clicked in {elapsed_visible:.2f}s | "
          f"Text: '{visible_btn.text}'")

finally:
    driver.quit()