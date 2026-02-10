from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.order_page_locators import OrderPageLocators

class OrderPage:
    def __init__(self, driver):
        self.driver = driver

    def fill_form(self, name, surname, address, metro, phone):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(OrderPageLocators.NAME)
        ).send_keys(name)
        self.driver.find_element(*OrderPageLocators.SURNAME).send_keys(surname)
        self.driver.find_element(*OrderPageLocators.ADDRESS).send_keys(address)

        metro_input = self.driver.find_element(*OrderPageLocators.METRO)
        metro_input.send_keys(metro)
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(OrderPageLocators.METRO_OPTION)
        ).click()

        self.driver.find_element(*OrderPageLocators.PHONE).send_keys(phone)
        self.driver.find_element(*OrderPageLocators.NEXT_BUTTON).click()
