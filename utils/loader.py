import yaml
import re
import time
import random
import os
from utils.context import Context

pattern = re.compile(r"\$\{(.+?)\}")


def eval_expression(expr):
    """支持的方法、环境变量、上下文变量、Python表达式"""

    if expr in Context.all():
        return Context.get(expr)
    if expr.startswith("ENV."):
        key = expr.split(".", 1)[1]
        return os.getenv(key, "")
    if expr == "now()":
        return int(time.time())
    if expr.startswith("random_int"):
        nums = expr[expr.find("(") + 1: expr.find(")")].split(",")
        return random.randint(int(nums[0]), int(nums[1]))
    if expr.startswith("py:"):
        return eval(expr[3:].strip())
    return expr


def render_value(value):
    if isinstance(value, str):
        match = pattern.findall(value)
        if not match:
            return value
        for expr in match:
            real_value = eval_expression(expr)
            value = value.replace("${" + expr + "}", str(real_value))
        return value
    if isinstance(value, dict):
        return {k: render_value(v) for k, v in value.items()}
    if isinstance(value, list):
        return [render_value(v) for v in value]
    return value


def load_yaml(path):
    data = yaml.safe_load(open(path, encoding="utf-8"))
    return render_value(data)


if __name__ == '__main__':
    os.environ["TEST_ENV"] = "HelloEnv"
    Context.set("test_context", "HelloContext")
    yaml_data = load_yaml("./data/sample.yaml")
    print(yaml_data)