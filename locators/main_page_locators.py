from selenium.webdriver.common.by import By

class MainPageLocators:
    URL = "https://qa-scooter.praktikum-services.ru/"
    COOKIE_BUTTON = (By.XPATH, '//*[@id="rcc-confirm-button"]')
    QUESTIONS = (By.CLASS_NAME, "accordion__button")
    ANSWERS = [
        (By.ID, "accordion__panel-0"),
        (By.ID, "accordion__panel-1"),
        (By.ID, "accordion__panel-2"),
        (By.ID, "accordion__panel-3"),
        (By.ID, "accordion__panel-4"),
        (By.ID, "accordion__panel-5"),
        (By.ID, "accordion__panel-6"),
        (By.ID, "accordion__panel-7"),
    ]
    TOP_ORDER_BUTTON = (By.XPATH, "//button[text()='Заказать']")
    BOTTOM_ORDER_BUTTON = (By.XPATH, "//div[contains(@class,'Home_FinishButton')]/button")
    SCOOTER_LOGO = (By.XPATH, "//a[@class='Header_LogoScooter__3lsAR']")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@href,'yandex')]")
