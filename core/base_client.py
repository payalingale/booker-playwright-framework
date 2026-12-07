import logging
import time
from core.masking import mask

logger = logging.getLogger(__name__)
SENSITIVE_HEADERS = {"cookie", "authorization"}


class ApiClient:
    "This is going to be a base class for calling apis"

    def __init__(self, request_context) -> None:
        self.request_context = request_context

    def get(self, path, **options):
        return self._send("GET", path, **options)

    def post(self, path, **options):
        return self._send("POST", path, **options)

    def put(self, path, **options):
        return self._send("PUT", path, **options)

    def delete(self, path, **options):
        return self._send("DELETE", path, **options)

    def _send(self, method, path, must_succeed=False, **options):
        "sends the request, logs it safely, optionally checks success"
