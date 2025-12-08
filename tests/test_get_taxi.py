import pytest
from pages.get_taxi_page import GetTaxiPage
from locators.get_taxi_locators import GetTaxiLocators
import allure
from conftest import driver_and_choose_fast_taxi
from helpers import TariffText, ExtraPanelText


@allure.suite("Тесты заказа тарифа такси")
class TestGetTaxi:

    @allure.title("Проверяем, что в списке тарифов есть тарифы по ТЗ")
    def test_get_taxi_activity_tariff(self, driver_and_choose_fast_taxi):
        page = GetTaxiPage(driver_and_choose_fast_taxi)

        with allure.step("Открываем форму со всеми заказами"):
            tariff_names = page.get_list_of_tariff_names()

        with allure.step("Проверяем что есть все тарифы"):
            assert len(tariff_names) > 0
            assert page.expected_tariff_in_list_of_tariff_names()

    @allure.title("Проверяем появление кнопки Ввести номер и заказать при выборе тарифа Быстрый")
    def test_call_taxi_activity_fast_route(self, driver_and_choose_fast_taxi):
        page = GetTaxiPage(driver_and_choose_fast_taxi)

        with allure.step("Открываем форму для ввода номера и тарифа"):
            button = page.get_text_by_locator(GetTaxiLocators.button_call_number)
            tariff_name = page.get_active_tariff_name(GetTaxiLocators.taxi_tariffs)

        with allure.step("Проверяем что появились кнопки 'Ввести номер' и 'Заказать'"):
            assert 'Ввести номер и заказать' in button
            assert 'Рабочий' in tariff_name

    @allure.title("В списке тарифов по умолчанию один тариф - активный")
    def test_tariffs_list_include_active_tariff(self, driver_and_choose_fast_taxi):
        page = GetTaxiPage(driver_and_choose_fast_taxi)
        assert page.tariff_active_in_tariff_list()

    @allure.title("При наведении на i отображается подсказка с информацией о тарифе")
    def test_focus_on_info_button_shows_info_panel(self, driver_and_choose_fast_taxi):
        page = GetTaxiPage(driver_and_choose_fast_taxi)

        with allure.step("При наведении на иконку появляется описание тарифа"):
            page.focus_on_info_icon(GetTaxiLocators.info_button_i)

        with allure.step("Проверяем что что описание соответствует ТЗ"):
            assert page.is_info_panel_visible()

    @allure.title("Проверяем карточки с информацией для всех тарифов такси на соответствие ТЗ")
    @pytest.mark.xfail(reason="описания тарифов Разговорчивый и Сонный перепутаны местами")
    @pytest.mark.parametrize('tariff_name, expected_texts', [
        ('work', TariffText.work),
        ('sleep', TariffText.sleep),
        ('holiday', TariffText.holiday),
        ('talk', TariffText.talk),
        ('glad', TariffText.glad),
        ('glam', TariffText.glam)])
    def test_title_and_description_info_panel_with_expected_texts(self, driver_and_choose_fast_taxi, tariff_name, expected_texts):
        page = GetTaxiPage(driver_and_choose_fast_taxi)
        page.click_tariff(tariff_name)

        with allure.step("Получаем текст из информационной панели"):
            page.focus_on_info_icon(GetTaxiLocators.info_button_i)
            actual_title = page.get_info_panel_title()
            actual_description = page.get_info_panel_description()

        with allure.step("Проверяем что значения соответствуют ожидаемым"):
            assert actual_title == expected_texts['title']
            assert actual_description == expected_texts['description']

    @allure.title("Проверяем, что все поля блока дополнительной информации присутствуют и заголовки соответствуют ТЗ")
    def test_extra_info_panel_include_phone_payment_comment_and_extra_wishes_fields(self, driver_and_choose_fast_taxi):
        page = GetTaxiPage(driver_and_choose_fast_taxi)
        assert (page.get_phone_field_text() == ExtraPanelText.phone and
                page.get_payment_field_text() == ExtraPanelText.pay_method and
                page.get_comment_field_text() == ExtraPanelText.comment and
                page.get_requirements_field_text() == ExtraPanelText.reqs and
                page.get_order_taxi_button_text() == ExtraPanelText.order)