from app.database import init_database
from app.api import WorkshopAPI

def main():
    init_database()
    
    api = WorkshopAPI()
    
    print("Бэкенд автомастерской запущен!")
    print("База данных готова к использованию")
    

if __name__ == "__main__":
    main()