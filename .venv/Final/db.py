
""" Модуль для работы с базой данных"""


import sqlite3
import csv
import json
import os
from models import Client, Product, Order

DB_FILE = "shop.db"

class Database:
    """ Класс для работы с базой данных SQLite."""

    def __init__(self):
        """ Конструктор класса, инициализирующий подключение к базе данных и создающий её структуру. """
        self.init_db()

    def init_db(self):
        """ Метод для создания структуры базы данных (таблиц), если они ещё не существуют. """
        os.makedirs("data", exist_ok=True)
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        # Создание таблицы клиентов
        cursor.execute(""" CREATE TABLE IF NOT EXISTS clients ( id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL, phone TEXT NOT NULL, address TEXT ) """)
        # Создание таблицы товаров
        cursor.execute(""" CREATE TABLE IF NOT EXISTS products ( id INTEGER PRIMARY KEY, name TEXT, price REAL ) """)
        # Создание таблицы заказов
        cursor.execute(""" CREATE TABLE IF NOT EXISTS orders ( id INTEGER PRIMARY KEY, client_id INTEGER NOT NULL, date TEXT NOT NULL, FOREIGN KEY (client_id) REFERENCES clients (id) ) """)
        # Создание таблицы связей заказов и товаров
        cursor.execute(""" CREATE TABLE IF NOT EXISTS order_items ( order_id INTEGER, product_id INTEGER, quantity INTEGER, FOREIGN KEY (order_id) REFERENCES orders (id), FOREIGN KEY (product_id) REFERENCES products (id) ) """)
        conn.commit()
        conn.close()

    def add_client(self, client: Client):
        """ Добавляет нового клиента в таблицу clients."""
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute(""" INSERT OR REPLACE INTO clients (id, name, email, phone, address) VALUES (?, ?, ?, ?, ?) """, (client.client_id, client.name, client.email, client.phone, client.address))
        conn.commit()
        conn.close()

    def add_product(self, product: Product):
        """ Добавляет новый товар в таблицу products."""
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute(""" INSERT OR REPLACE INTO products (id, name, price) VALUES (?, ?, ?) """, (product.product_id, product.name, product.price))
        conn.commit()
        conn.close()

    def add_order(self, order: Order):
        """ Добавляет новый заказ в таблицу orders и создаёт связь с товарами в таблице order_items."""
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute(""" INSERT INTO orders (id, client_id, date) VALUES (?, ?, ?) """, (order.order_id, order.client_id, order.date))
        for product, qty in order.items:
            cursor.execute(""" INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?) """, (order.order_id, product.product_id, qty))
        conn.commit()
        conn.close()

    def get_clients(self):
        """ Возвращает список всех клиентов из таблицы clients."""
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clients")
        rows = cursor.fetchall()
        conn.close()
        return [Client(*row) for row in rows]

    def get_products(self):
        """ Возвращает список всех товаров из таблицы products. Returns ------- list of Product Список объектов класса Product, представляющих товары. """
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()
        conn.close()
        return [Product(*row) for row in rows]

    def get_orders(self):
        """ Возвращает список всех заказов из таблицы orders вместе с информацией о продуктах."""
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders")
        order_rows = cursor.fetchall()
        orders = []
        for row in order_rows:
            order = Order(row[0], row[1], row[2])
            cursor.execute(""" SELECT p.id, p.name, p.price, oi.quantity FROM order_items oi JOIN products p ON oi.product_id = p.id WHERE oi.order_id = ? """, (order.order_id,))
            items = cursor.fetchall()
            for pid, pname, pprice, qty in items:
                product = Product(pid, pname, pprice)
                order.add_item(product, qty)
            orders.append(order)
        conn.close()
        return orders

