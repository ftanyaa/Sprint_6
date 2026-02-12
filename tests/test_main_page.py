import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage
from data.urls import DZEN_URL_PART

@allure.feature("Навигация")
@allure.story("Переход по логотипу Яндекса")
def test_click_yandex_logo(driver):
    page = MainPage(driver)
    page.open()
    page.click_yandex_logo()
    driver.switch_to.window(driver.window_handles[1])
    WebDriverWait(driver, 10).until(
        lambda d: DZEN_URL_PART in d.current_url
    )

@allure.feature("Навигация")
@allure.story("Переход по логотипу Самоката")
def test_click_scooter_logo(driver):
    page = MainPage(driver)
    page.open()
    page.click_scooter_logo()
    WebDriverWait(driver, 10).until(
        lambda d: d.current_url.endswith("/")
    )
