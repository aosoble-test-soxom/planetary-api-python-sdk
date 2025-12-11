"""SDK Client"""

class Client:
    def __init__(self, base_url: str, api_key: str | None = None):
        self.base_url = base_url
        self.api_key = api_key

    def ping(self) -> dict:
        return {"status": "ok"}
