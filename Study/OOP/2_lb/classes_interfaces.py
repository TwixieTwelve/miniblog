"""
Заголовочный файл (интерфейсы классов)
Содержит только описания классов без реализации
"""
from abc import ABC, abstractmethod

class StudentInterface(ABC):
    """Интерфейс класса Student"""
    @abstractmethod
    def __init__(self, last_name="", first_name="", middle_name="", 
                 birth_date="", address="", phone="", faculty="", course=0):
        pass
    
    @abstractmethod
    def get_full_name(self):
        pass
    
    @abstractmethod
    def get_info(self):
        pass

class TrainInterface(ABC):
    """Интерфейс класса Train"""
    @abstractmethod
    def __init__(self, destination="", train_number="", departure_time="", 
                 general_seats=0, coupe_seats=0, platzkart_seats=0):
        pass
    
    @abstractmethod
    def get_total_seats(self):
        pass
    
    @abstractmethod
    def get_info(self):
        pass

class ComplexNumberInterface(ABC):
    """Интерфейс класса ComplexNumber"""
    @abstractmethod
    def __init__(self, real=0, imaginary=0):
        pass
    
    @abstractmethod
    def get_module(self):
        pass
    
    @abstractmethod
    def __str__(self):
        pass

class TriangleInterface(ABC):
    """Интерфейс класса Triangle"""
    @abstractmethod
    def __init__(self, a=1, b=1, c=1):
        pass
    
    @abstractmethod
    def is_valid(self):
        pass
    
    @abstractmethod
    def get_area(self):
        pass
    
    @abstractmethod
    def get_perimeter(self):
        pass