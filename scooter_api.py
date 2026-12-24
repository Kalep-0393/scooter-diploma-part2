import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from configuration import ORDERS_PATH, ORDER_TRACK_PATH, REQUEST_TIMEOUT_SECONDS


def create_order(base_url, order):
    request = Request(
        f"{base_url}{ORDERS_PATH}",
        data=json.dumps(order).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
        return response.status, response.read()


def get_order_by_track_status_code(base_url, track):
    # API принимает номер отслеживания в параметре запроса t.
    query = urlencode({"t": track})
    with urlopen(
        f"{base_url}{ORDER_TRACK_PATH}?{query}",
        timeout=REQUEST_TIMEOUT_SECONDS,
    ) as response:
        return response.status
