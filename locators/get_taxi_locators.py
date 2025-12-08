from selenium.webdriver.common.by import By


class GetTaxiLocators:

    button_call_number = (By.XPATH, ".//span[@class = 'smart-button-main']") # перенести
    taxi_tariffs = (By.XPATH, ".//div[@class='tcard-title']")
    info_button_i = (By.XPATH, ".//div[@class='tcard active']/button[@class = 'i-button tcard-i active']") # кнопка информации i
    active_title = (By.XPATH, ".//div[@class='tcard active']//div[@class = 'i-title']")
    active_description = (By.XPATH, ".//div[@class='tcard active']//div[@class = 'i-dPrefix']")
    text_phone_field = (By.CLASS_NAME, "np-text")
    text_payment_info = (By.CLASS_NAME, "pp-text")
    text_comment_field = (By.XPATH, ".//input[@id='comment']/../label")
    text_requirements = (By.CLASS_NAME, 'reqs-head')
    text_get_taxi_button = (By.CLASS_NAME, "smart-button-main")
    text_extra_wishes_reqs_arrow = (By.CLASS_NAME, 'reqs-arrow')
    extra_info_panel = (By.XPATH, ".//*[@class='tariff-picker shown']")
    extra_info_laptop_checkbox = (By.XPATH, ".//*[@class='slider round']")