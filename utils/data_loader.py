import json
from config.settings import ROOT_DIR


def load_json(file_name: str) -> dict:
    path = ROOT_DIR / "test_data" / file_name
    with open(path, encoding="utf-8") as file:
        return json.load(file)