import jsonpath
from utils.context import Context


def extract_data(extractors, response_json):
    for key, rule in extractors.items():
        value = jsonpath.jsonpath(response_json, rule)
        if value:
            Context.set(key, value[0])


if __name__ == '__main__':
    extract_data({"token": "$.token"}, {"token": "123456"})
    print(Context.get("token"))