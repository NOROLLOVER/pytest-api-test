import pytest
import requests
from requests import session


class TestApplicationAdd:
    base_url = "http://192.168.60.37:7088"
    common_headers = {
        "Accept": "application/json, text/plain, */*",
        "Authorization": "Basic c2FiZXI6c2FiZXJfc2VjcmV0"
    }

    def get_headers(self, login_token):
        headers = TestApplicationAdd.common_headers.copy()
        headers["Arcana-Auth"] = f"bearer {login_token}"
        return headers

    def setup_method(self):
        self.session = requests.session()

    # 新增应用
    @pytest.mark.order(1)
    def test_application_add(self, login_token):
        headers = self.get_headers(login_token)
        url = f"{self.base_url}/arcana-system/system/app/submit"
        for pop in range(1, 11):
            data = {
                "name": f"新建应用{pop}",
                "defaultApp": False,
                "remark": f"{self.base_url}/#/system-manage/add",
                "sort": 1,
                "address": f"{self.base_url}/#/system-manage/add",
                "area": "",
                "source": 3,
                "categoryId": "1985255434820284417",
                "icon": "/icons/database.png",
                "addToken": False,
                "advancedSetting": False,
                "i18nNames": {
                    "en_US": "",
                    "zh_CN": f"新建应用{pop}"
                },
                "multiOpen": False,
                "i18nRemark": {
                    "en_US": "",
                    "zh_CN": f"{self.base_url}/#/system-manage/add"
                },
                "switchApp": None,
                "code": 90001
            }

            response = self.session.request(url=url, method="POST", headers=headers, json=data)
            assert response.status_code == 200

    # 查询应用列表
    @pytest.mark.order(2)
    def test_application_list(self, login_token):
        headers = self.get_headers(login_token)
        # 获取应用列表
        app_list_url = f"{self.base_url}/arcana-system/system/app/list/by"
        params = {
            "categoryId": "1985255434820284417",
            "name": "",
            "current": 1,
            "size": 20,
            "ascs": "sort",
            "descs": "update_time"
        }
        try:
            response = self.session.request(url=app_list_url, method="GET", headers=headers, params=params)
            assert response.status_code == 200
            print("aaaa")
            print(response.text)
        except Exception as e:
            print("发生异常：", e)  # 捕获并打印异常

    # 删除应用
    @pytest.mark.order(3)
    def test_application_del(self, login_token):
        headers = {
            "Accept": "application/json, text/plain, */*",
            "Arcana-Auth": f"bearer {login_token}",
            "Authorization": "Basic c2FiZXI6c2FiZXJfc2VjcmV0"
        }
        # 获取应用列表
        app_list_url = f"{self.base_url}/arcana-system/system/app/list/by"
        params = {
            "categoryId": "1985255434820284417",
            "name": "",
            "current": 1,
            "size": 20,
            "ascs": "sort",
            "descs": "update_time"
        }

        # 删除应用
        app_del_url = f"{self.base_url}/arcana-system/system/app/remove"
        try:
            # 获取应用列表
            response = self.session.request(url=app_list_url, method="GET", headers=headers, params=params)
            if not response or response.status_code != 200:
                raise ValueError("获取响应数据失败，请检查接口")
            print(response.json())
            app_list = response.json()["data"]["records"]

            for app_info in app_list:
                params = {
                    "ids": f"{app_info['id']}"
                }
                response_del = self.session.request(method="GET", url=app_del_url, headers=headers, params=params)
                print(response_del.json())

        except Exception as e:
            print(e)

    def teardown_method(self):
        self.session.close()
