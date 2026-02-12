import pytest
import allure
from pages.main_page import MainPage
from data.accordion_data import ANSWERS

@allure.feature("FAQ")
@allure.story("Проверка работы аккордеона вопросов")
@pytest.mark.parametrize("index, expected_text", list(enumerate(ANSWERS)))
def test_accordion_questions(driver, index, expected_text):
    page = MainPage(driver)
    page.open()
    page.click_question(index)
    assert expected_text in page.get_answer_text(index)
