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
        "verify": "adu2yMV919KxeUzXoNy9cRJUiKStJk5CGW4Yh1v1c0xhsKGKcXFEb6VCaJFyINDMd2YpyEmMJZreC6RRWV06b02g2KsRvI2XmwUyZumqyqDy2fDtFN6ZUqFC8+zRyCctN7PBwapDhAxOgkBPMC8lsaSSXnc2sjN+p+BAutEW/5D7NJAMFLXgnt194RV1X951zGohbzkfYMQON2Kg6g3xfc3tt39XoX1QdwSq/RXR077EknNZLVP2NcdtF1mvjshAvSbF8psYf466E10T+0DaqibKxpt+R8W7c8NIZMmMZKTT1gD5Au6B/szs1L30KE87rVuum9ajRLff1koCU5izfA=="
    }

    session = requests.session()
    try:
        response = session.request(url=login_url, method=method, headers=headers, json=data)
        response_json = response.json()
        access_token = response_json.get("access_token")
        if not access_token:
            raise ValueError("登录接口异常，或登录失败，请检查接口数据")
        return access_token
    except Exception as e:
        print(f"服务器异常，原因:{e}")
    finally:
        session.close()


if __name__ == '__main__':
    login_token()
