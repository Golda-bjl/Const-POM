from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class AboutPage(BasePage):
    
    def scroll_actions(self):
        self.driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")
        time.sleep(1)
        self.driver.execute_script("window.scrollTo(0,-1000);")
        time.sleep(1)
