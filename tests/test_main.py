from pages.main_page import MainPage
from  locators.main_locators import MainLocators
import allure
from helpers import address_one, address_two


@allure.suite("Тесты главной страницы")
class TestMainPage:
    @allure.title("Проверяем отрисовку точек начала и конца маршрута")
    def test_points_of_route_on_the_map(self, driver):
        main = MainPage(driver)

        with allure.step("Вводим адреса для отрисовки маршрута"):
            main.input_start_address(address_one)
            main.input_end_address(address_two)
            points = main.get_list_of_travel_points()

        with allure.step("Проверяем отрисовку"):
            assert len(points) == 2

    @allure.title("Проверяем отображение блока с выбранным маршрутом при вводе разных адресов")
    def test_points_of_route_on_the_map_and_two_different_address(self, driver):
        main = MainPage(driver)

        with allure.step("Вводим адреса для отрисовки маршрута"):
            main.input_start_address(address_one)
            main.input_end_address(address_two)

        with allure.step("Проверяем отображение блока с выбранным маршрутом"):
            assert main.visibility_of_route_panel()

    @allure.title("Проверяем отображение блока с выбранным маршрутом при вводе одинаковых адресов")
    def test_points_of_route_on_the_map_and_two_same_address(self, driver):
        main = MainPage(driver)

        with allure.step("Вводим одинаковые адреса для отрисовки маршрута"):
            main.input_start_address(address_two)
            main.input_end_address(address_two)
            text = main.get_text_by_locator(MainLocators.free_car)
            duration = main.get_text_by_locator(MainLocators.free_duration)

        with allure.step("Проверяем отображение для блока с одинаковыми адресами"):
            assert 'Авто Бесплатно' in text
            assert 'В пути 0 мин.' in duration

    @allure.title("Проверяем переключение между видами маршрутов (Оптимальный\Быстрый)")
    def test_switching_between_route_types(self, driver):
        main = MainPage(driver)
        main.input_addresses()

        with allure.step("Получаем текст для вкладки'Быстрый' и стоимость поездки"):
            text_quick = main.get_fast_tab_text()
            price = main.get_text_from_price_description()
            main.click_route(MainLocators.optim)

        with allure.step("Получаем стоимость поездки на вкладке 'оптимальный'"):
            price_new = main.get_text_from_price_description()
            text_optim = main.get_optimal_tab_text()

        with allure.step("Сравниваем полученные значения и убеждаемся что вкладки переключились"):
            assert text_optim != text_quick
            assert "Оптимальный" in text_optim and "Быстрый" in text_quick
            assert price != price_new

    @allure.title("Проверяем переключение на тариф Свой и становятся активными типы передвижения")
    def test_switching_own_route_types(self, driver):
        main = MainPage(driver)
        main.input_addresses()

        with allure.step("Получаем текст для вкладки 'Быстрый'"):
            text_quick = main.get_fast_tab_text()

        with allure.step("Переключаемся на вкладку 'Свой'"):
            main.click_route(MainLocators.own)

        with allure.step("Получаем текст вкладки 'Свой'"):
            text_own = main.get_own_tab_text()

        with allure.step("Получаем активность для всех опций"):
            assert text_quick != text_own
            assert main.all_options_activity()

    @allure.title("Проверяем активность кнопки Вызвать такси при выборе тарифа Быстрый")
    def test_call_taxi_activity_route_quick(self, driver):
        main = MainPage(driver)
        main.input_addresses()
        text = main.get_text_by_locator(MainLocators.button_call_taxi)

        assert 'Вызвать такси' in text

    @allure.title("Проверяем активность кнопки Забронировать при выборе тарифа Свой и типа Драйв")
    def test_book_button_active_on_own_tariff_with_drive(self, driver):
        main = MainPage(driver)
        main.input_addresses()
        main.call_own_taxi_route()
        button_text = main.get_book_button_text()

        assert 'Забронировать' in button_text