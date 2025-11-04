import pytest
import json

import requests


class TestNotice:
    def test_notice_unread_count(self, login_token):
        session = requests.session()
        try:
            url = "http://192.168.60.37:7088/arcana-system/desk/notice/unread-count"
            method = "GET"
            headers = {
                "Accept": "application/json, text/plain, */*",
                "Arcana-Auth": f"bearer {login_token}",
                "Authorization": "Basic c2FiZXI6c2FiZXJfc2VjcmV0",
                "Content-Type": "application/json"
            }

            response = session.request(url=url, method=method, headers=headers, params=None)
            assert response.status_code == 200

            if not response.json().get("msg"):
                raise ValueError("操作失败，请检查接口数据")

            assert response.json().get("msg") == "操作成功"


        except Exception as e:
            print(f"接口请求异常，错误原因：{e}")

        finally:
            session.close()
