import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
ENV = os.getenv("TEST_ENV", "qa").lower()

load_dotenv(ROOT_DIR / "config" / f"{ENV}.env")


class Settings:
    ENV = ENV
    UI_BASE_URL = os.getenv("UI_BASE_URL")
    API_BASE_URL = os.getenv("API_BASE_URL")
    UI_USERNAME = os.getenv("UI_USERNAME")
    UI_PASSWORD = os.getenv("UI_PASSWORD")
    API_USERNAME = os.getenv("API_USERNAME")
    API_PASSWORD = os.getenv("API_PASSWORD")