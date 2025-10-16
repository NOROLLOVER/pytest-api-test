import json
from http.client import responses

import pytest
import requests


class TestLogin:
    def test_login(self):
        url = "http://117.157.75.198:9083/admin-api/system/auth/login"
        method = "POST"
        headers = {
            "Accept": "application/json",
        }
        data = {
            "tenantId": 1,
            "username": "admin",
            "password": "admin123",
            "token": "4b099192e03d9d4725e4",
            "captchaType": "easyCaptcha",
            "captchaVerification": "36"
        }
        session = requests.session()
        response = session.request(url=url, method=method, headers=headers,json=data).json()
        assert response["msg"] is not None and response["msg"] != "请求的租户标识未传递，请进行排查"
