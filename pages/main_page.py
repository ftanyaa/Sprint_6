from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    def open(self):
        self._driver.get(MainPageLocators.URL)

    def click_question(self, index):
        questions = WebDriverWait(self._driver, 10).until(
            EC.presence_of_all_elements_located(MainPageLocators.QUESTIONS)
        )
        question = questions[index]
        self._driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", question)
        for _ in range(3):
            try:
                question.click()
                return
            except ElementClickInterceptedException:
                self._driver.execute_script("window.scrollBy(0, -50);")
        self._driver.execute_script("arguments[0].click();", question)

    def get_answer_text(self, index):
        answer = WebDriverWait(self._driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.ANSWERS[index])
        )
        return answer.text

    def click_yandex_logo(self):
        self._safe_click(MainPageLocators.YANDEX_LOGO)


    def click_top_order(self):
        self._safe_click(MainPageLocators.TOP_ORDER_BUTTON)

    def click_bottom_order(self):
        self._safe_click(MainPageLocators.BOTTOM_ORDER_BUTTON)

    def click_scooter_logo(self):
        self._safe_click(MainPageLocators.SCOOTER_LOGO)

    def click_cookie_button(self):
        self._safe_click(MainPageLocators.COOKIE_BUTTON)

    def _safe_click(self, locator):
        element = WebDriverWait(self._driver, 10).until(
            EC.element_to_be_clickable(locator)
        )
        self._driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        for _ in range(3):
            try:
                element.click()
                return
            except ElementClickInterceptedException:
                self._driver.execute_script("window.scrollBy(0, -50);")
        self._driver.execute_script("arguments[0].click();", element)
