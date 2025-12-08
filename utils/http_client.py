import requests
from utils.context import Context

class HttpClient:
    @staticmethod
    def request(method, url, headers=None, **kwargs):
        token = Context.get("token")
        base_url = Context.get("base_url", "")
        if base_url and url.startswith("/"):
            url = base_url.rstrip("/") + url
        headers = headers or {}
        if token:
            headers["Arcana-Auth"] = f"Bearer {token}"
        return requests.request(method=method, url=url, headers=headers, **kwargs)

if __name__ == "__main__":
    res = HttpClient.request("GET", "/arcana-llm-service/console/api/index")
    print(res.json())
