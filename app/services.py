from peewee import *
from datetime import datetime, date
from app.models import *
from decimal import Decimal

class ClientService:
    @staticmethod
    def create_client(name, phone, email=None, address=None):
        try:
            return Client.create(
                name=name,
                phone=phone,
                email=email,
                address=address
            )
        except IntegrityError:
            raise ValueError("Клиент с таким телефоном уже существует")

    @staticmethod
    def get_client_orders(client_id):
        return (Order
                .select()
                .join(Car)
                .where(Car.client == client_id)
                .order_by(Order.created_at.desc()))

class CarService:
    @staticmethod
    def add_car(client_id, brand, model, year, license_plate, vin=None):
        try:
            return Car.create(
                client=client_id,
                brand=brand,
                model=model,
                year=year,
                license_plate=license_plate,
                vin=vin
            )
        except IntegrityError:
            raise ValueError("Автомобиль с таким VIN или номером уже существует")

class OrderService:
    @staticmethod
    def create_order(car_id, employee_id, service_type_id, description, estimated_cost):
        return Order.create(
            car=car_id,
            employee=employee_id,
            service_type=service_type_id,
            description=description,
            estimated_cost=estimated_cost
        )

    @staticmethod
    def update_order_status(order_id, status):
        order = Order.get_by_id(order_id)
        order.status = status
        
        if status == 'in_progress' and not order.started_at:
            order.started_at = datetime.now()
        elif status == 'completed' and not order.completed_at:
            order.completed_at = datetime.now()
            order.actual_cost = order.estimated_cost  # Можно изменить логику расчета
        
        order.save()
        return order

    @staticmethod
    def add_part_to_order(order_id, part_id, quantity):
        part = Part.get_by_id(part_id)
        if part.quantity_in_stock < quantity:
            raise ValueError(f"Недостаточно деталей на складе. Доступно: {part.quantity_in_stock}")
        
        # Уменьшаем количество на складе
        part.quantity_in_stock -= quantity
        part.save()
        
        return OrderPart.create(
            order=order_id,
            part=part_id,
            quantity=quantity,
            unit_price=part.price
        )

    @staticmethod
    def get_todays_orders():
        today = date.today()
        return (Order
                .select()
                .where(Order.created_at >= today)
                .order_by(Order.created_at.desc()))

class ReportService:
    @staticmethod
    def get_financial_report(start_date, end_date):
        """Отчет по доходам за период"""
        completed_orders = (Order
                           .select(fn.SUM(Order.actual_cost).alias('total_income'))
                           .where(
                               (Order.status == 'completed') &
                               (Order.completed_at.between(start_date, end_date))
                           ))
        
        return completed_orders.get().total_income or 0

    @staticmethod
    def get_employee_performance(employee_id, start_date, end_date):
        """Статистика работы сотрудника"""
        orders = (Order
                 .select()
                 .where(
                     (Order.employee == employee_id) &
                     (Order.completed_at.between(start_date, end_date)) &
                     (Order.status == 'completed')
                 ))
        
        total_orders = orders.count()
        total_income = sum(order.actual_cost for order in orders if order.actual_cost)
        
        return {
            'total_orders': total_orders,
            'total_income': total_income
        }