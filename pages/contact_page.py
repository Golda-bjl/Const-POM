from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class ContactPage(BasePage):

    name = (By.ID, "id_name")
    email = (By.ID, "id_email")
    phone = (By.ID, "id_phone")
    project_type = (By.ID, "id_project_type")
    location = (By.ID, "id_location")
    message = (By.ID, "id_message")
    submit = (By.CLASS_NAME, "submit-btn")
    alert = (By.CSS_SELECTOR, "div.alert.alert--success")

    def fill_form(self, name, email, phone, project, location, message):
        self.send_keys(self.name, name)
        self.send_keys(self.email, email)
        self.send_keys(self.phone, phone)

        Select(self.get_element(self.project_type)).select_by_visible_text(project)
        Select(self.get_element(self.location)).select_by_visible_text(location)

        self.send_keys(self.message, message)

    def submit_form(self):
        self.driver.execute_script("window.scrollTo(500,1000)")
        self.click(self.submit)

    def get_alert_text(self):
        return self.get_element(self.alert).text