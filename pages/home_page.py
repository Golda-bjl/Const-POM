from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class HomePage(BasePage):

    name_input = (By.CSS_SELECTOR, "input[type='text']")
    phone_input = (By.CSS_SELECTOR, "input[type='tel']")
    project_type = (By.CLASS_NAME, "form-select")
    location = (By.XPATH, "//label[text()='Location']/following-sibling::select")
    book_btn = (By.CLASS_NAME, "btn-book")

    navbar = (By.ID, "navbar")
    ai_btn = (By.ID, "aiAgentBtn")
    chat_input = (By.ID, "aiChatInput")
    send_btn = (By.ID, "aiSendBtn")

    services_link = (By.LINK_TEXT, "Services")
    projects_link = (By.XPATH, "//a[contains(@href,'/projects/')]")
    about_link = (By.XPATH, "//a[contains(@href,'/about/')]")
    contact_link = (By.XPATH, "//a[contains(@href,'/contact/')]")

    def enter_details(self, name, phone):
        self.send_keys(self.name_input, name)
        self.send_keys(self.phone_input, phone)

    def select_project_type(self, text):
        Select(self.get_element(self.project_type)).select_by_visible_text(text)

    def select_location(self, text):
        Select(self.get_element(self.location)).select_by_visible_text(text)

    def click_book(self):
        self.click(self.book_btn)

    def open_navbar(self):
        element = self.get_element(self.navbar)
        if element.is_enabled():
            element.click()

    def use_ai_chat(self, message):
        self.click(self.ai_btn)
        self.send_keys(self.chat_input, message)
        self.click(self.send_btn)
        self.click(self.ai_btn)

    def go_to_services(self):
        self.click(self.services_link)

    def go_to_projects(self):
        self.click(self.projects_link)

    def go_to_about(self):
        self.click(self.about_link)

    def go_to_contact(self):
        self.click(self.contact_link)