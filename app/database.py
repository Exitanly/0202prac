from app.models import database, create_tables, initialize_sample_data
from config import Config

def init_database():
    create_tables()
    initialize_sample_data()
    print("База данных инициализирована")

def get_db():
    return database