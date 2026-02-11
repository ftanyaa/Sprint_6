import pytest
import allure
from pages.main_page import MainPage

answers = [
    "Сутки — 400 рублей",
    "Пока что у нас так: один заказ — один самокат",
    "Допустим, вы оформляете заказ на 8 мая",
    "Только начиная с завтрашнего дня",
    "Пока что нет",
    "Самокат приезжает к вам с полной зарядкой",
    "Да, пока самокат не привезли",
    "Да, обязательно"
]

@allure.feature("FAQ")
@allure.story("Проверка работы аккордеона вопросов")
@pytest.mark.parametrize("index, expected_text", list(enumerate(answers)))
def test_accordion_questions(driver, index, expected_text):
    page = MainPage(driver)
    page.open()
    page.click_question(index)
    assert expected_text in page.get_answer_text(index)
