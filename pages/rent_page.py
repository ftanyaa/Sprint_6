from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from locators.rent_page_locators import RentPageLocators

class RentPage:
    def __init__(self, driver):
        self.driver = driver

    def fill_rent_form(self, date, period, color):
        date_input = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(RentPageLocators.DATE_INPUT)
        )
        date_input.click()
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)
        self.driver.execute_script("arguments[0].dispatchEvent(new Event('change'))", date_input)

        self.driver.find_element(*RentPageLocators.PERIOD_DROPDOWN).click()
        if period == "сутки":
            self.driver.find_element(*RentPageLocators.PERIOD_OPTION_DAY).click()
        else:
            self.driver.find_element(*RentPageLocators.PERIOD_OPTION_FOUR_DAYS).click()

        if color == "black":
            self.driver.find_element(*RentPageLocators.COLOR_BLACK).click()
        else:
            self.driver.find_element(*RentPageLocators.COLOR_GREY).click()

    def confirm_order(self):
        order_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//*[@id='root']/div/div[2]/div[3]/button[2]"))
        )
        order_btn.click()

        confirm_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(RentPageLocators.CONFIRM_BUTTON)
        )
        confirm_btn.click()

    def is_order_created(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "Order_ModalHeader__3FDaJ"))
        ).is_displayed()
