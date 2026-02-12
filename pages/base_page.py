from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self._driver = driver

    def find(self, locator):
        return WebDriverWait(self._driver, 10).until(
            EC.presence_of_element_located(locator)
        )

    def click(self, locator):
        element = WebDriverWait(self._driver, 10).until(
            EC.element_to_be_clickable(locator)
        )
        self._driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()
