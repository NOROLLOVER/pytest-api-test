import yaml
import pytest
from utils.load_yaml import ParseYaml


class TsetSqlConfig:
    with open("../data/mysql_config.yaml", encoding="utf-8") as file:
        variable = {
            "base_url": "192.168.60.37:13306",
            "mysql_host": "192.168.60.37",
            "mysql_port": "13306",
            "mysql_user": "root",
            "mysql_password": "Welcome@2022",
            "mysql_database": "arcana_paas"
        }
        config_data = ParseYaml()._replace_variable(yaml.safe_load(file), variable)

    BASE_URL = config_data["mysql_config"]["base_url"]
    HOST = config_data["mysql_config"]["mysql_host"]
    PORT = config_data["mysql_config"]["mysql_port"]
    USER = config_data["mysql_config"]["mysql_user"]
    PASSWORD = config_data["mysql_config"]["mysql_password"]
    DATABASE = config_data["mysql_config"]["mysql_database"]


if __name__ == '__main__':
    print(TsetSqlConfig.DATABASE)
