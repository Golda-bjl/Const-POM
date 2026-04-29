from selenium import webdriver
from pages.home_page import HomePage
from pages.services_page import ServicesPage
from pages.projects_page import ProjectsPage
from pages.about_page import AboutPage
from pages.contact_page import ContactPage
import time

driver = webdriver.Chrome()
driver.get("https://construction-ai-5at9.onrender.com/")
driver.maximize_window()

print("Homepage Loaded")

home = HomePage(driver)
home.enter_details("Selvi", "9629466940")
home.select_project_type("Residential")
home.select_location("Salem")
home.click_book()
print("Request sent")

home.open_navbar()
home.use_ai_chat("Hai.")

home.go_to_services()
services = ServicesPage(driver)
services.scroll_actions()
print("Services page loaded")

home.go_to_projects()
projects = ProjectsPage(driver)
projects.filter_commercial()
print("Viewed")

home.go_to_about()
about = AboutPage(driver)
about.scroll_actions()
print("Scrolled down and up")

home.go_to_contact()
contact = ContactPage(driver)
contact.fill_form(
    "Selvi",
    "gnanaselvi@gmail.com",
    "9629466940",
    "Commercial",
    "Salem",
    "I need a drawing of 3 floors Hotel structure."
)
contact.submit_form()
time.sleep(2)

print("Alert:", contact.get_alert_text())

driver.quit()