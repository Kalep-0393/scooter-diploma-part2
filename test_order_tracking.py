# Кристина Лепанова, 49-я когорта — Финальный проект. Инженер по тестированию плюс
import json
import os
import unittest
from datetime import date, timedelta
from urllib.parse import urlencode
from urllib.request import Request, urlopen


class OrderTrackingTest(unittest.TestCase):
    def test_get_order_by_track(self):
        base_url = os.environ.get("SCOOTER_BASE_URL", "").rstrip("/")
        self.assertTrue(base_url, "Укажите адрес стенда в SCOOTER_BASE_URL")

        order = {
            "firstName": "Анна",
            "lastName": "Тестовая",
            "address": "Москва, Тестовая улица, дом 10",
            "metroStation": 204,
            "phone": "+79991234567",
            "rentTime": 2,
            "deliveryDate": (date.today() + timedelta(days=1)).isoformat(),
            "comment": "Тестовый заказ",
            "color": ["BLACK"],
        }
        create_request = Request(
            f"{base_url}/api/v1/orders",
            data=json.dumps(order).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(create_request, timeout=15) as response:
            self.assertEqual(response.status, 201)
            track = json.load(response)["track"]

        query = urlencode({"t": track})
        with urlopen(f"{base_url}/api/v1/orders/track?{query}", timeout=15) as response:
            self.assertEqual(response.status, 200)
