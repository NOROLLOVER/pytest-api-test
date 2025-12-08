import time
from string import Template
from tempfile import template

import pytest
import requests
import yaml
from requests import session
from utils.load_yaml import ParseYaml



class TestApplicationYaml:
    with open("../../../../data/test_application.yaml", encoding="utf-8") as file:
        yaml_data = yaml.safe_load(file)
        config = yaml_data["config"]
        test_cases = yaml_data["test_cases"]

    session = requests.session()



    def test_add_application(self, login_token):
        variable = {
            "login_token": login_token,
            "base_url": self.config["base_url"],
            "category_id": self.config["category_id"],
            "app_code": self.config["app_code"],
            "timestamp": time.time(),
            "index": "1"
        }

        add_case_old = self.test_cases[1]

        print(add_case_old)

        add_case_new = ParseYaml()._replace_variable(add_case_old,variable)

        print(add_case_new)
        base_url = add_case_new["config"]["base_url"]
        url = add_case_new["request"]["url"]
        method = add_case_new["request"]["method"]
        headers = add_case_new["request"]["headers"]
        params = add_case_new["request"]["params"]

        print(url,"\n",method,"\n",headers,"\n",params,"\n")

        response = self.session.request(url =base_url + url,method=method,headers=headers,params=params)

        print(response.status_code)

