from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProjectsPage(BasePage):

    commercial_btn = (By.XPATH, "//button[contains(@data-filter,'commercial')]")

    def filter_commercial(self):
        self.click(self.commercial_btn)
        self.driver.execute_script("window.scrollTo(0,500)")