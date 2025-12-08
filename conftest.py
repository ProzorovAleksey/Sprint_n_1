import allure
import pytest
from selenium import webdriver
from helpers import base_url
from pages.main_page import MainPage
from pages.get_taxi_page import GetTaxiPage


@allure.title("Главная страница яндекс маршруты")
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(base_url)
    driver.maximize_window()
    yield driver
    driver.quit()

@allure.title("Ввод двух адресов на главной странице яндекс маршруты")
@pytest.fixture
def driver_with_addresses(driver):
    page = MainPage(driver)
    page.input_addresses()
    return driver

@allure.title("Выбор тарифа такси - Быстрый")
@pytest.fixture
def driver_and_choose_fast_taxi(driver_with_addresses):
    page = MainPage(driver_with_addresses)
    page.call_fast_taxi_route()
    return driver_with_addresses

@allure.title("Поиск такси (тариф Рабочий + столик для ноутбука)")
@pytest.fixture
def driver_and_order_taxi(driver_and_choose_fast_taxi):
    page = GetTaxiPage(driver_and_choose_fast_taxi)
    page.click_tariff('work')
    page.click_on_extra_wishes_title()
    page.scroll_down_extra_panel()
    page.click_on_extra_info_laptop_checkbox()
    page.click_on_extra_info_get_taxi_button()
    return driver_and_choose_fast_taxi