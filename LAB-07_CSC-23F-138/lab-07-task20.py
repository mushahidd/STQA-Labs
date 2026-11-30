import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By


class PhoneFieldValidationTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_phone_rejects_alphabets(self):
        driver = self.driver
        driver.get("https://demoqa.com/automation-practice-form")
        time.sleep(2)

        phone_field = driver.find_element(By.ID, "userNumber")
        submit_btn = driver.find_element(By.ID, "submit")

        phone_field.clear()
        phone_field.send_keys("abcdefghij")

        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)

        invalid_msg = phone_field.get_attribute("validationMessage")
        invalid_border = phone_field.value_of_css_property("border-color")
        is_valid_alpha = driver.execute_script("return arguments[0].checkValidity();", phone_field)

        print("\n--- Task 20: Phone Number Validation Results ---")
        print(f"Input 'abcdefghij' -> valid={is_valid_alpha} | border-color={invalid_border} | message='{invalid_msg}'")
        self.assertFalse(is_valid_alpha, "Phone field should reject alphabetical characters.")
        self.assertTrue(len(invalid_msg) > 0, "Validation message should appear for alphabetical input.")

        phone_field.clear()
        phone_field.send_keys("0300123456")
        time.sleep(1)

        valid_msg = phone_field.get_attribute("validationMessage")
        is_valid_digits = driver.execute_script("return arguments[0].checkValidity();", phone_field)
        print(f"Input '0300123456' -> valid={is_valid_digits} | message='{valid_msg}'")
        self.assertTrue(is_valid_digits, "Phone field should accept a valid 10-digit number.")

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()