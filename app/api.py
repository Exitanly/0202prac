from typing import List, Dict, Any
from datetime import datetime, date
from app.services import *
from app.models import *

class WorkshopAPI:
    
    # Клиенты
    def create_client(self, name: str, phone: str, email: str = None, address: str = None) -> Dict[str, Any]:
        try:
            client = ClientService.create_client(name, phone, email, address)
            return {
                'success': True,
                'client': {
                    'id': client.id,
                    'name': client.name,
                    'phone': client.phone,
                    'email': client.email
                }
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_clients(self) -> List[Dict[str, Any]]:
        clients = Client.select().order_by(Client.name)
        return [{
            'id': client.id,
            'name': client.name,
            'phone': client.phone,
            'email': client.email,
            'cars_count': client.cars.count()
        } for client in clients]
    
    # Автомобили
    def add_car(self, client_id: int, brand: str, model: str, year: int, 
                license_plate: str, vin: str = None) -> Dict[str, Any]:
        try:
            car = CarService.add_car(client_id, brand, model, year, license_plate, vin)
            return {
                'success': True,
                'car': {
                    'id': car.id,
                    'brand': car.brand,
                    'model': car.model,
                    'year': car.year,
                    'license_plate': car.license_plate
                }
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_client_cars(self, client_id: int) -> List[Dict[str, Any]]:
        cars = Car.select().where(Car.client == client_id)
        return [{
            'id': car.id,
            'brand': car.brand,
            'model': car.model,
            'year': car.year,
            'license_plate': car.license_plate,
            'vin': car.vin
        } for car in cars]
    
    # Заказы
    def create_order(self, car_id: int, employee_id: int, service_type_id: int,
                    description: str, estimated_cost: float) -> Dict[str, Any]:
        try:
            order = OrderService.create_order(
                car_id, employee_id, service_type_id, description, estimated_cost
            )
            return {
                'success': True,
                'order': {
                    'id': order.id,
                    'status': order.status,
                    'estimated_cost': float(order.estimated_cost)
                }
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def update_order_status(self, order_id: int, status: str) -> Dict[str, Any]:
        try:
            order = OrderService.update_order_status(order_id, status)
            return {
                'success': True,
                'order': {
                    'id': order.id,
                    'status': order.status
                }
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_todays_orders(self) -> List[Dict[str, Any]]:
        orders = OrderService.get_todays_orders()
        return [{
            'id': order.id,
            'car': f"{order.car.brand} {order.car.model}",
            'client': order.car.client.name,
            'service': order.service_type.name,
            'status': order.status,
            'estimated_cost': float(order.estimated_cost),
            'created_at': order.created_at.isoformat()
        } for order in orders]
    
    # Справочники
    def get_service_types(self) -> List[Dict[str, Any]]:
        services = ServiceType.select()
        return [{
            'id': service.id,
            'name': service.name,
            'base_price': float(service.base_price),
            'estimated_duration': service.estimated_duration
        } for service in services]
    
    def get_employees(self) -> List[Dict[str, Any]]:
        employees = Employee.select().where(Employee.is_active == True)
        return [{
            'id': employee.id,
            'name': employee.name,
            'position': employee.position
        } for employee in employees]
    
    # Отчеты
    def get_financial_report(self, start_date: str, end_date: str) -> Dict[str, Any]:
        try:
            start = datetime.fromisoformat(start_date)
            end = datetime.fromisoformat(end_date)
            income = ReportService.get_financial_report(start, end)
            
            return {
                'success': True,
                'report': {
                    'period': f"{start_date} - {end_date}",
                    'total_income': float(income)
                }
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}