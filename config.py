import os
from pathlib import Path

BASE_DIR = Path(__file__).parent

class Config:
    DATABASE_PATH = BASE_DIR / "auto_workshop.db"
    DEBUG = True