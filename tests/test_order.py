import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.rent_page import RentPage

@pytest.mark.parametrize(
    "use_top_button, name, surname, address, metro, phone",
    [
        (True, "Иван", "Иванов", "Москва", "Сокольники", "89990000000"),
        (False, "Анна", "Петрова", "Москва", "Бульвар Рокоссовского", "89991111111"),
    ]
)
@allure.feature("Заказ самоката")
@allure.story("Проверка полной формы аренды")
def test_order_scooter_flow(driver, use_top_button, name, surname, address, metro, phone):
    with allure.step("Открываем главную страницу"):
        main_page = MainPage(driver)
        main_page.open()

    with allure.step("Нажимаем кнопку 'Заказать'"):
        if use_top_button:
            main_page.click_top_order()
        else:
            main_page.click_bottom_order()

    with allure.step("Заполняем форму личных данных"):
        order_page = OrderPage(driver)
        order_page.fill_form(name, surname, address, metro, phone)

    with allure.step("Заполняем форму аренды"):
        rent_page = RentPage(driver)
        if use_top_button:
            rent_page.fill_rent_form("23.02.2026", "сутки", "black")
        else:
            rent_page.fill_rent_form("28.02.2026", "четверо суток", "grey")
    with allure.step("Подтверждаем заказ"):
        rent_page.confirm_order()
    with allure.step("Проверяем, что заказ создан"):
        assert rent_page.is_order_created()

