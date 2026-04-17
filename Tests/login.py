import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
import time
import unittest

from Locators import locators
from Pages.loginPage import LoginPage
from Pages.homePage import HomePage
import HtmlTestRunner


class LoginTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        cls.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        cls.driver.implicitly_wait(10)
        cls.driver.maximize_window()
        print("Browser Launched")

    def test_login_not_valid(self):
        print("Running Invalid Login Test")

        driver = self.driver
        login = LoginPage(driver)

        login.enter_username('Admin')
        login.enter_password('wrongPassword')
        login.click_login()

        actual_text = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, locators.Locators.alert_message_xpath))
        ).text

        self.assertIn('Invalid credentials', actual_text)
        print("Invalid Login Test Passed")

    def test_login_valid(self):
        print("Running Valid Login Test")

        login = LoginPage(self.driver)
        login.enter_username('Admin')
        login.enter_password('admin123')
        login.click_login()

        expected_url = 'https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index'
        WebDriverWait(self.driver, 10).until(EC.url_to_be(expected_url))

        self.assertEqual(self.driver.current_url, expected_url)
        print("Valid Login Successful")

        homePage = HomePage(self.driver)
        homePage.click_dropdown()
        homePage.logout()
        time.sleep(2)

    # ✅ FIXED EDGE CASE TEST
    def test_login_empty_fields(self):
        print("Running Empty Login Test")

        login = LoginPage(self.driver)
        login.enter_username('')
        login.enter_password('')
        login.click_login()

        # Check URL remains login page
        current_url = self.driver.current_url
        self.assertIn("login", current_url)

        print("Empty Login Test Passed")

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        print("Test Completed & Browser Closed")


if __name__ == '__main__':
    unittest.main(testRunner=HtmlTestRunner.HTMLTestRunner(
        output='./Reports'
    ))