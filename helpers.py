base_url = "https://ez-route.stand.praktikum-services.ru/"

address_one = "Хамовнический вал, 34"
address_two = "Зубовский бульвар, 37"
tariff_list = ["Рабочий", "Сонный", "Отпускной", "Разговорчивый", "Утешительный", "Глянцевый"]

class TariffText:
    work = {"title": "Рабочий", "description": "Для деловых особ, которых отвлекают"}
    sleep = {"title": "Сонный", "description": "Для тех, кто не выспался"}
    holiday = {"title": "Отпускной", "description": "Если пришла пора отдохнуть"}
    talk = {"title": "Разговорчивый", "description": "Если мысли не выходят из головы"}
    glad = {"title": "Утешительный", "description": "Если хочется свернуться калачиком"}
    glam = {"title": "Глянцевый", "description": "Если нужно блистать"}

class ExtraPanelText:
    phone = "Телефон"
    pay_method = "Способ оплаты"
    comment = "Комментарий водителю..."
    reqs = "Требования к заказу"
    order = "Ввести номер и заказать"

class WaitTaxiText:
    title = "Поиск машины"
    cancel_button = "Отменить"
    details_button = "Детали"
    finish_order = " мин. и приедет"