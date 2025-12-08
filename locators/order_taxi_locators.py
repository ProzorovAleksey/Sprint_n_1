from selenium.webdriver.common.by import By


class OrderTaxiLocators:

    taxi_title = (By.XPATH, ".//*[@class='order-header-title']")
    timer = (By.XPATH, ".//*[@class='order-header-time']")
    cancel_button = (By.XPATH, ".//div[text()='Отменить']/../button")
    cancel_button_text = (By.XPATH, ".//div[text()='Отменить']")
    details_button = (By.XPATH, ".//div[text()='Детали']/../button")
    details_button_text = (By.XPATH, ".//div[text()='Детали']")
    trip_cost = (By.XPATH, ".//div[contains(text(), 'Стоимость') or contains(@class, 'cost')]")
    details_panel = (By.XPATH, ".//div[contains(@class, 'details') or contains(@class, 'trip-info')]")
    additional_info_title = (By.XPATH, ".//div[contains(text(), 'Еще про поездку') or contains(@class, 'additional-info')]")