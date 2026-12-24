from datetime import date, timedelta


def make_order_data():
    # Завтрашнюю дату вычисляем при каждом запуске, чтобы заказ не устаревал.
    delivery_date = (date.today() + timedelta(days=1)).isoformat()
    return {
        "firstName": "Анна",
        "lastName": "Тестовая",
        "address": "Москва, Тестовая улица, дом 10",
        "metroStation": 204,
        "phone": "+79991234567",
        "rentTime": 2,
        "deliveryDate": delivery_date,
        "comment": "Тестовый заказ",
        "color": ["BLACK"],
    }
