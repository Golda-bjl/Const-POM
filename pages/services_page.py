from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class ServicesPage(BasePage):

    get_btn = (By.CLASS_NAME, "btn")
    discuss_btn = (By.XPATH, "//button[text()='Discuss Your Project']")

    def scroll_actions(self):
        self.driver.execute_script("window.scrollTo(0,500)")
        self.get_element(self.get_btn)
        time.sleep(1)

        self.driver.execute_script("window.scrollTo(500,1000)")
        self.get_element(self.discuss_btn)
        time.sleep(1)

        self.driver.execute_script("window.scrollTo(0,-1000)")