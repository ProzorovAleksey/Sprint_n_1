from pages.base_page import BasePage
from locators.order_taxi_locators import OrderTaxiLocators
import allure


class OrderTaxiPage(BasePage):
    @allure.step("Получаем заголовок окна поиска такси")
    def get_title_text(self):
        return self.get_text_by_locator(OrderTaxiLocators.taxi_title)

    @allure.step("Получаем текст кнопки Отменить")
    def get_cancel_button_text(self):
        return self.get_text_by_locator(OrderTaxiLocators.cancel_button_text)

    @allure.step("Получаем текст кнопки Детали")
    def get_details_button_text(self):
        return self.get_text_by_locator(OrderTaxiLocators.details_button_text)

    @allure.step("Проверяем, что отображается таймер")
    def is_timer_visible(self):
        try:
            self.find_element_with_visibility_wait(OrderTaxiLocators.timer)
            return True
        except TimeoutError:
            return False

    @allure.step("ждем, пока таймер закончит отсчет")
    def wait_for_zero_timer(self):
        self.wait_text_is_visible(OrderTaxiLocators.timer, "00:01")
        self.wait_change_of_element(OrderTaxiLocators.timer, "00:01")

    @allure.step("Нажимаем кнопку Отменить")
    def click_cancel_button(self):
        self.click_on_element(OrderTaxiLocators.cancel_button)

    @allure.step("Проверяем, закрылось ли окно поиска такси")
    def is_search_window_closed(self):
        return not self.element_is_visible(OrderTaxiLocators.taxi_title, timeout=3)

    @allure.step("Нажимаем кнопку Детали")
    def click_details_button(self):
        self.click_on_element(OrderTaxiLocators.details_button)

    @allure.step("Ждем открытия панели деталей поездки")
    def wait_for_details_panel_to_open(self):
        self.find_element_with_visibility_wait(OrderTaxiLocators.details_panel)

    @allure.step("Получаем текст стоимости поездки")
    def get_trip_cost_text(self):
        return self.get_text_by_locator(OrderTaxiLocators.trip_cost)

    @allure.step("Проверяем отображается ли блок с деталями поездки")
    def is_details_panel_visible(self):
        return self.element_is_visible(OrderTaxiLocators.details_panel)

    @allure.step("Получаем заголовок дополнительной информации из деталей поездки")
    def get_additional_info_title_text(self):
        return self.get_text_by_locator(OrderTaxiLocators.additional_info_title)