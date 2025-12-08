import os.path

import pytest
import yaml

from utils.yaml_handler import LoadYaml

@pytest.fixture(scope="session", autouse=False)
def config():
    """全局配置"""
    path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config\config.yaml")
    if not os.path.exists(path):
        raise FileNotFoundError(f"配置文件不存在: {path}")
    return path


@pytest.fixture(scope="session", autouse=False)
def headers_cfg(config):
    """请求头配置"""
    yaml_data = LoadYaml.load_yaml(config)
    headers = yaml_data.get("headers", {})
    if not yaml_data:
        raise ValueError("配置文件为空")
    return headers

@pytest.fixture(scope="session", autouse=False)
def base_url(config):
    """请求地址"""
    yaml_data = LoadYaml.load_yaml(config)
    if not yaml_data:
        raise ValueError("配置文件为空")
    base_url = yaml_data.get("base_url", "")
    return base_url

def test_fixture(config, headers_cfg, base_url):
    print("配置文件路径:", config)
    print("配置文件内容:", LoadYaml.load_yaml(config))
    print("请求头:", headers_cfg)
    print("请求地址:", base_url)
