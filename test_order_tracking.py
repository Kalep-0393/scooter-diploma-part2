# Кристина Лепанова, 49-я когорта — Финальный проект. Инженер по тестированию плюс
import json
import unittest

from configuration import get_base_url
from order_data import make_order_data
from scooter_api import create_order, get_order_by_track_status_code


class OrderTrackingTest(unittest.TestCase):
    def test_get_order_by_track(self):
        base_url = get_base_url()

        # Сначала создаём заказ и проверяем, что API подтвердил создание.
        create_status, create_body = create_order(base_url, make_order_data())
        self.assertEqual(create_status, 201)

        # Запрашиваем именно созданный заказ по треку из ответа POST.
        track = json.loads(create_body)["track"]
        order_status = get_order_by_track_status_code(base_url, track)
        self.assertEqual(order_status, 200)
