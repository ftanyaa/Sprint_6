import allure
from pages.main_page import MainPage
from data.urls import DZEN_URL_PART
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@allure.feature("Навигация")
@allure.story("Переход по логотипу Самоката")
def test_click_scooter_logo(driver):
    page = MainPage(driver)
    page.open()
    driver.find_element("xpath", "//a[@href='/']").click()
    assert driver.current_url == page.driver.current_url

@allure.feature("Навигация")
@allure.story("Переход по логотипу Яндекса")
def test_click_yandex_logo(driver):
    page = MainPage(driver)
    page.open()
    driver.find_element("xpath", "//a[contains(@href,'yandex')]").click()
    driver.switch_to.window(driver.window_handles[1])
    
    WebDriverWait(driver, 10).until(
        lambda d: DZEN_URL_PART in d.current_url
    )
    
    assert DZEN_URL_PART in driver.current_url