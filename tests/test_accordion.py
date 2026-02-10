import pytest
import allure
from pages.main_page import MainPage

@allure.feature("FAQ")
@allure.story("Проверка работы аккордеона вопросов")
@pytest.mark.parametrize(
    "index",
    [0, 1, 2, 3, 4, 5, 6, 7]
)
def test_accordion_questions(driver, index):
    with allure.step("Открываем главную страницу"):
        page = MainPage(driver)
        page.open()
        page.click_question(index)
        assert page.get_answer_text(index) != ""
