from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.main_page_locators import MainPageLocators

class MainPage:
    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(MainPageLocators.URL)
        WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable(MainPageLocators.COOKIE_BUTTON)
        ).click()

    def click_question(self, index):
        question = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(MainPageLocators.QUESTIONS)
        )[index]
        self.driver.execute_script("arguments[0].scrollIntoView(true);", question)
        self.driver.execute_script("arguments[0].click();", question)

    def get_answer_text(self, index):
        answer = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.ANSWERS[index])
        )
        return answer.text

    def click_top_order(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.TOP_ORDER_BUTTON)
        ).click()

    def click_bottom_order(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(MainPageLocators.BOTTOM_ORDER_BUTTON)
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
        self.driver.execute_script("arguments[0].click();", button)
