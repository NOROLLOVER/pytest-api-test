import yaml
import os


class LoadYaml:

    @classmethod
    def load_yaml(cls, file_path):
        try:
            with open(file_path, encoding='utf-8') as file:
                data = yaml.safe_load(file)
                return data
        except Exception as e:
            raise RuntimeError(f"Failed to load YAML file: {e}")
