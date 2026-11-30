import unittest
from datetime import datetime
from selenium import webdriver
import time


class TimestampedFailureScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def save_failure_screenshot(self, test_name):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"failure_{test_name}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        print(f"\n[FAILURE] Saved timestamped screenshot: {filename}")

    def test_google_title_fail_demo(self):
        try:
            self.driver.get("https://www.google.com")
            time.sleep(2)
            self.assertIn("NonExistentTitle", self.driver.title)
        except AssertionError:
            self.save_failure_screenshot(self._testMethodName)
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()