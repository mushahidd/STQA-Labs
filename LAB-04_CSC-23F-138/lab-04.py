from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

MY_NAME = "Mushahid"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://demoqa.com/alerts")
    time.sleep(2)

    alert_btn = driver.find_element(By.ID, "alertButton")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", alert_btn)
    alert_btn.click()

    wait.until(EC.alert_is_present())
    simple_alert = driver.switch_to.alert
    print("Simple Alert text:", simple_alert.text)
    simple_alert.accept()
    print("Simple Alert accepted.\n")
    time.sleep(1)

    confirm_btn = driver.find_element(By.ID, "confirmButton")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", confirm_btn)
    confirm_btn.click()

    wait.until(EC.alert_is_present())
    confirm_alert = driver.switch_to.alert
    print("Confirm Dialog text:", confirm_alert.text)
    confirm_alert.dismiss()  # Click Cancel

    confirm_result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    print("Confirm Page Result:", confirm_result.text)
    print()
    time.sleep(1)

    prompt_btn = driver.find_element(By.ID, "promtButton")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", prompt_btn)
    prompt_btn.click()

    wait.until(EC.alert_is_present())
    prompt_alert = driver.switch_to.alert
    print("Prompt Message:", prompt_alert.text)
    prompt_alert.send_keys(MY_NAME)
    prompt_alert.accept()

    prompt_result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult")))
    print("Prompt Response:", prompt_result.text)

    assert MY_NAME in prompt_result.text, f"Expected '{MY_NAME}' in '{prompt_result.text}'"
    print("Verification Passed: Name appears in the prompt response.")

    driver.save_screenshot("lab04_alerts_result.png")
    print("Screenshot saved as: lab04_alerts_result.png")
    time.sleep(2)

finally:
    driver.quit()