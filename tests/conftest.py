import pytest
import json
import requests


# 登录相关fixture
@pytest.fixture(scope="session")
def login_token():
    login_url = "http://192.168.60.37:7088/arcana-auth/oauth/token"
    method = "POST"
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Arcana-Auth": "bearer",
        "Authorization": "Basic c2FiZXI6c2FiZXJfc2VjcmV0",
        "Content-Type": "application/json"
    }
    data = {
        "username": "admin",
        "password": "25d55ad283aa400af464c76d713c07ad",
        "remember": False,
        "tenantId": "000000",
        "grant_type": "password",
        "scope": "all",
        "verify": "lOEMFjoiPb9AveU3xThtKSC+HkvBoPd5JNwPMak2yt6+U65HtsWu54gp76Azyu5ZbQp8V/4/TZcxKX4GRxTqBDgQAdK08q2Hl5qMPkCDI3sYCIEZQfLvgzkBdxEnXNWF74wzXxxDgzgosrt3fS4tbWKmHL2DgfE22fgASGoeEMq0eATGzC34cpkFHI2seV0iTUxpyiSqLPghX9ms+m6rWpvgjYs43f1teHf+gxszIiJSUMYbBAUSkacLlcAekWZRanwFw0Sto/vcnXphbZU1X3vX5HFejiTovIj80XwcPJRh9hLmR5DYrp9raaVlZ1NRdZa3X7HwYfvnZsNYIdHGjw=="
    }

    session = requests.session()
    try:
        response = session.request(url=login_url, method=method, headers=headers, json=data)
        response_json = response.json()
        access_token = response_json.get("access_token")
        if not access_token:
            raise ValueError("登录接口异常，或登录失败，请检查接口数据")
        print(f"登录成功，token数据:{access_token}")

        return access_token
    except Exception as e:
        print(f"服务器异常，原因:{e}")
    finally:
        session.close()


if __name__ == '__main__':
    login_token()
