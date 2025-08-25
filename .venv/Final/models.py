""" Модуль для определения моделей данных."""


import re
from datetime import datetime

class Person:
    """Базовый класс для клиентов (наследование)"""
    def __init__(self, name, email, phone):
        """ Инициализирует экземпляр класса Person."""
        self.name = name
        self.email = self._validate_email(email)
        self.phone = self._validate_phone(phone)

    def _validate_email(self, email):
        """ Валидация указанного адреса электронной почты."""
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            raise ValueError("Некорректный email")
        return email

    def _validate_phone(self, phone):
        """ Валидация указанного номера телефона."""
        if not re.match(r"^\+?\d{1,14}$", phone):
            raise ValueError("Некорректный номер телефона")
        return phone

    """ Представляет объект в виде строки."""
    def __str__(self):
        return f"{self.name} ({self.email})"


class Client(Person):
    """ Специфичный класс клиента, наследуется от базового класса Person."""

    def __init__(self, client_id, name, email, phone, address=""):
        """ Инициализирует экземпляр класса Client."""
        super().__init__(name, email, phone)
        self.__client_id = client_id  # приватное поле
        self.address = address
        self.orders = []  # агрегация заказов

    @property
    def client_id(self):
        """ Геттер для приватного поля client_id."""
        return self.__client_id

    def add_order(self, order):
        """ Добавляет заказ в список заказов клиента."""
        self.orders.append(order)

    def total_orders(self):
        """ Возвращает количество заказов, сделанных клиентом."""
        return len(self.orders)

    def total_spent(self):
        """ Рассчитывает сумму денег, потраченных клиентом на покупки.
        Returns ------- float Общая сумма расходов клиента. """
        return sum(order.total_cost() for order in self.orders)

    def __str__(self):
        """ Преобразует объект клиента в строку."""
        return f"Client[ID: {self.client_id}, Name: {self.name}, Orders: {len(self.orders)}]"


class Product:
    """ Класс для описания товара."""
    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price

    def __str__(self):
        return f"Product[ID: {self.product_id}, Name: {self.name}, Price: {self.price}]"


class Order:
    """Класс Заказ (полиморфизм: метод total_cost переопределяется)"""
    def __init__(self, order_id, client_id, date=None):
        self.order_id = order_id
        self.client_id = client_id
        self.date = date or datetime.now().strftime("%Y-%m-%d")
        self.items = []  # Список кортежей (product, quantity)

    def add_item(self, product: Product, quantity: int):
        if quantity <= 0:
            raise ValueError("Количество должно быть > 0")
        self.items.append((product, quantity))

    def total_cost(self):
        return sum(p.price * q for p, q in self.items)

    def __str__(self):
        """ Преобразует объект заказа в строку."""
        return f"Order[ID: {self.order_id}, Client: {self.client_id}, Total: {self.total_cost()}]"