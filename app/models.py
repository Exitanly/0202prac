from peewee import *
from datetime import datetime
from config import Config

database = SqliteDatabase(Config.DATABASE_PATH)

class BaseModel(Model):
    class Meta:
        database = database

class Client(BaseModel):
    name = CharField(max_length=100)
    phone = CharField(max_length=20, unique=True)
    email = CharField(max_length=100, null=True)
    address = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)

class Car(BaseModel):
    client = ForeignKeyField(Client, backref='cars')
    brand = CharField(max_length=50)
    model = CharField(max_length=50)
    year = IntegerField()
    vin = CharField(max_length=17, unique=True, null=True)
    license_plate = CharField(max_length=15)
    created_at = DateTimeField(default=datetime.now)

class ServiceType(BaseModel):
    name = CharField(max_length=100)
    description = TextField(null=True)
    base_price = DecimalField(max_digits=10, decimal_places=2, default=0)
    estimated_duration = IntegerField()  # в минутах

class Employee(BaseModel):
    name = CharField(max_length=100)
    position = CharField(max_length=50)
    phone = CharField(max_length=20)
    email = CharField(max_length=100, null=True)
    hire_date = DateField()
    is_active = BooleanField(default=True)

class Order(BaseModel):
    car = ForeignKeyField(Car, backref='orders')
    employee = ForeignKeyField(Employee, backref='orders')
    service_type = ForeignKeyField(ServiceType, backref='orders')
    status = CharField(
        choices=[
            ('pending', 'Ожидание'),
            ('in_progress', 'В работе'),
            ('completed', 'Завершено'),
            ('cancelled', 'Отменено')
        ],
        default='pending'
    )
    description = TextField()
    estimated_cost = DecimalField(max_digits=10, decimal_places=2)
    actual_cost = DecimalField(max_digits=10, decimal_places=2, null=True)
    created_at = DateTimeField(default=datetime.now)
    started_at = DateTimeField(null=True)
    completed_at = DateTimeField(null=True)

class Part(BaseModel):
    name = CharField(max_length=100)
    description = TextField(null=True)
    price = DecimalField(max_digits=10, decimal_places=2)
    quantity_in_stock = IntegerField(default=0)
    min_quantity = IntegerField(default=5)

class OrderPart(BaseModel):
    order = ForeignKeyField(Order, backref='parts_used')
    part = ForeignKeyField(Part, backref='order_usage')
    quantity = IntegerField(default=1)
    unit_price = DecimalField(max_digits=10, decimal_places=2)

def create_tables():
    with database:
        database.create_tables([
            Client, Car, ServiceType, Employee, 
            Order, Part, OrderPart
        ])

def initialize_sample_data():
    if not ServiceType.select().exists():
        services = [
            {'name': 'Замена масла', 'base_price': 1500, 'estimated_duration': 60},
            {'name': 'Замена тормозных колодок', 'base_price': 3000, 'estimated_duration': 120},
            {'name': 'Диагностика двигателя', 'base_price': 2000, 'estimated_duration': 90},
            {'name': 'Замена шин', 'base_price': 1000, 'estimated_duration': 45},
        ]
        ServiceType.insert_many(services).execute()