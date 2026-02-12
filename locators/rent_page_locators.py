from selenium.webdriver.common.by import By

class RentPageLocators:
    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    PERIOD_DROPDOWN = (By.CLASS_NAME, "Dropdown-placeholder")
    PERIOD_OPTION_DAY = (By.XPATH, "//div[text()='сутки']")
    PERIOD_OPTION_FOUR_DAYS = (By.XPATH, "//div[text()='четверо суток']")
    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    ORDER_BUTTON = (By.XPATH, "//*[@id='root']/div/div[2]/div[3]/button[2]")
    CONFIRM_BUTTON = (By.XPATH, "//button[contains(text(), 'Да')]")
    SUCCESS_TEXT = (By.CLASS_NAME, "Order_ModalHeader__3FDaJ")
    MODAL = (By.XPATH, "//div[contains(@class, 'Order_Modal')]")