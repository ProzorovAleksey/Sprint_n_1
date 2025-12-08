from selenium.webdriver.common.by import By


class MainLocators:

    from_locator = (By.ID, "from")
    end_locator = (By.ID, "to")
    points = (By.XPATH, ".//ymaps[contains(@class, 'ymaps-2-1-79-route-pin__text')]/ymaps[@id]") # Точки начала и конца маршрута на карте
    route_panel = (By.XPATH, ".//div[@class='type-picker shown']") # панель маршрута на карте
    free_car = (By.XPATH, ".//div[@class='text' and text()='Авто Бесплатно']")
    free_duration = (By.XPATH, ".//div[@class='duration' and text()='В пути 0 мин.']")
    route_description_text_locator = (By.CLASS_NAME, "text")
    route_tab = (By.XPATH, ".//div[@class='modes-container']/div[contains(@class, 'mode')]") # вкладки - маршруты - получаем список вкладок
    text_car = (By.CLASS_NAME, "text")
    duration_car = (By.CLASS_NAME, "duration")
    optim = (By.XPATH, ".//div[@class='mode' and text()='Оптимальный']")
    fast = (By.XPATH, ".//div[@class='mode active' and text()='Быстрый']")
    own = (By.XPATH, ".//div[@class='mode' and text()='Свой']")
    car_option = (By.XPATH, ".//img[contains(@src, 'car.')]/..")
    walk_option = (By.XPATH, ".//img[contains(@src, 'walk')]/..")
    taxi_option = (By.XPATH, ".//img[contains(@src, 'taxi')]/..")
    bike_option = (By.XPATH, ".//img[contains(@src, 'bike')]/..")
    scooter_option = (By.XPATH, ".//img[contains(@src, 'scooter')]/..")
    drive_option = (By.XPATH, ".//img[contains(@src, 'drive')]/..")
    button_call_taxi = (By.XPATH, ".//div[@class = 'results-container']//button")
    button_book_car = (By.XPATH, ".//button[@class='button round']")