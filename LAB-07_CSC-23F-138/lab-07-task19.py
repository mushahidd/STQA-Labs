import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By


class RequiredFieldValidationTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_empty_required_fields(self):
        driver = self.driver
        driver.get("https://demoqa.com/automation-practice-form")
        time.sleep(2)

        submit_btn = driver.find_element(By.ID, "submit")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)

        required_fields = [
            ("First Name", By.ID, "firstName"),
            ("Last Name", By.ID, "lastName"),
            ("Gender (Male radio)", By.ID, "gender-radio-1"),
            ("Mobile Number", By.ID, "userNumber"),
        ]

        print("\n--- Task 19: Required Field Validation Results ---")
        for label, by, locator in required_fields:
            field = driver.find_element(by, locator)
            validation_msg = field.get_attribute("validationMessage")
            border_color = field.value_of_css_property("border-color")
            is_valid = driver.execute_script("return arguments[0].checkValidity();", field)

            print(f"{label}: valid={is_valid} | border-color={border_color} | message='{validation_msg}'")
            self.assertFalse(is_valid, f"{label} should be invalid when empty.")
            self.assertTrue(len(validation_msg) > 0, f"{label} should display a validation message.")

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()