""" Модуль графического пользовательского интерфейса GUI на Tkinter """
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from models import Client, Product, Order
from db import Database
from analysis import top_5_clients_by_orders, sales_trend, client_product_graph


class App:
    """ Главный класс приложения, реализующий графический интерфейс системы учета заказов."""

    def __init__(self, root):
        """ Инициализатор класса App."""
        self.root = root
        self.db = Database()
        self.setup_ui()

    def setup_ui(self):
        """ Устанавливает общую структуру пользовательского интерфейса, включает создание вкладок и основных элементов. """
        self.root.title("Система учета заказов")
        self.root.geometry("800x600")

        tab_control = ttk.Notebook(self.root)
        tab_control.pack(expand=1, fill="both")

        # Создание вкладок интерфейса
        self.create_client_tab(tab_control)
        self.create_order_tab(tab_control)
        self.create_analysis_tab(tab_control)
        self.create_import_export_tab(tab_control)

    def create_client_tab(self, parent):
        """ Формирует вкладку для ввода и сохранения данных о клиентах."""
        tab = ttk.Frame(parent)
        parent.add(tab, text="Клиенты")

        # Элементы формы для ввода данных о клиенте
        tk.Label(tab, text="Имя:").grid(row=0, column=0)
        self.client_name = tk.Entry(tab)
        self.client_name.grid(row=0, column=1)

        tk.Label(tab, text="Email:").grid(row=1, column=0)
        self.client_email = tk.Entry(tab)
        self.client_email.grid(row=1, column=1)

        tk.Label(tab, text="Телефон:").grid(row=2, column=0)
        self.client_phone = tk.Entry(tab)
        self.client_phone.grid(row=2, column=1)

        tk.Label(tab, text="Адрес:").grid(row=3, column=0)
        self.client_address = tk.Entry(tab)
        self.client_address.grid(row=3, column=1)

        # Кнопка для добавления клиента
        tk.Button(tab, text="Добавить клиента", command=self.add_client).grid(row=4, column=0, columnspan=2)

    def add_client(self):
        """ Функция-обработчик кнопки "Добавить клиента".
        Записывает введённые данные о клиенте в базу данных. """
        try:
            # Генерация уникального ID клиента и сохранение объекта
            client = Client(
                client_id=len(self.db.get_clients()) + 1,
                name=self.client_name.get(),
                email=self.client_email.get(),
                phone=self.client_phone.get(),
                address=self.client_address.get()
            )
            self.db.add_client(client)
            messagebox.showinfo("Успех", "Клиент добавлен!")
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))

    def create_order_tab(self, parent):
        """ Формирует вкладку для внесения заказов."""
        tab = ttk.Frame(parent)
        parent.add(tab, text="Заказы")

        # Поле для выбора клиента
        tk.Label(tab, text="Client ID:").grid(row=0, column=0)
        self.order_client_id = tk.Entry(tab)
        self.order_client_id.grid(row=0, column=1)

        # Поле для выбора товара
        tk.Label(tab, text="Product ID:").grid(row=1, column=0)
        self.order_product_id = tk.Entry(tab)
        self.order_product_id.grid(row=1, column=1)

        # Количество товара
        tk.Label(tab, text="Количество:").grid(row=2, column=0)
        self.order_quantity = tk.Entry(tab)
        self.order_quantity.grid(row=2, column=1)

        # Кнопка для добавления заказа
        tk.Button(tab, text="Добавить заказ", command=self.add_order).grid(row=3, column=0, columnspan=2)

    def add_order(self):
        """ Обработчик нажатия кнопки "Добавить заказ".
        Сохраняет новую покупку в базе данных. """
        try:
            # Генерируем уникальный ID заказа и сохраняем его
            order = Order(
                order_id=len(self.db.get_orders()) + 1,
                client_id=int(self.order_client_id.get())
            )
            product = Product(int(self.order_product_id.get()), "Товар", 100.0)
            order.add_item(product, int(self.order_quantity.get()))
            self.db.add_order(order)
            messagebox.showinfo("Успех", "Заказ добавлен!")
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))

    def create_analysis_tab(self, parent):
        """ Формирует вкладку для отображения аналитической информации и графики."""
        tab = ttk.Frame(parent)
        parent.add(tab, text="Анализ и графика")

        # Размещение кнопок для запуска различных типов анализа
        tk.Button(tab, text="Топ 5 клиентов", command=top_5_clients_by_orders).pack(pady=10)
        tk.Button(tab, text="Динамика продаж", command=sales_trend).pack(pady=10)
        tk.Button(tab, text="График покупок", command=client_product_graph).pack(pady=10)

    def create_import_export_tab(self, parent):
        """ Формирует вкладку для импорта и экспорта данных."""
        tab = ttk.Frame(parent)
        parent.add(tab, text="Импорт/Экспорт")

        # Интерфейс для импорта и экспорта данных
        tk.Button(tab, text="Импорт из CSV", command=self.import_csv).pack(pady=10)
        tk.Button(tab, text="Экспорт в JSON", command=self.export_json).pack(pady=10)

    def import_csv(self):
        """ Позволяет выбрать файл CSV и загрузить данные из него в базу данных. """
        filename = filedialog.askopenfilename(filetypes=[('CSV Files', '*.csv')])
        if filename:
            try:
                self.db.import_data_from_csv(filename)
                messagebox.showinfo('Импорт', 'Данные успешно импортированы!')
            except Exception as e:
                messagebox.showerror('Ошибка импорта', str(e))

    def export_json(self):
        """ Экспортирует данные из базы данных в файл формата JSON. """
        filename = filedialog.asksaveasfilename(filetypes=[('JSON', '*.json')])
        if filename:
            try:
                self.db.export_data_to_json(filename)
                messagebox.showinfo('Экспотр', 'Данные успешно экспортированы!')
            except Exception as e:
                messagebox.showerror('Ошибка экспорта', str(e))
