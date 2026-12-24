import os


def get_base_url():
    base_url = os.environ.get("SCOOTER_BASE_URL", "").strip().rstrip("/")
    if not base_url:
        raise RuntimeError("Укажите адрес стенда в SCOOTER_BASE_URL")
    return base_url


ORDERS_PATH = "/api/v1/orders"
ORDER_TRACK_PATH = "/api/v1/orders/track"
REQUEST_TIMEOUT_SECONDS = 15
