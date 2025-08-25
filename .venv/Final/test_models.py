
"""Тесты для models"""

import unittest
from models import Client, Product, Order

class TestModels(unittest.TestCase):
    def test_client_valid_email(self):
        client = Client(1, "Сергей Иванов", "ivan@example.com", "+79898989898")
        self.assertEqual(client.email, "ivan@example.com")

    def test_client_invalid_email(self):
        with self.assertRaises(ValueError):
            Client(1, "Сергей Иванов", "invalid*email", "+79898989898")

    def test_product_price(self):
        product = Product(1, "Планшет", 100000)
        self.assertEqual(product.price, 100000)

    def test_order_total_cost(self):
        order = Order(1, 1)
        product = Product(1, "Ручка", 100)
        order.add_item(product, 2)
        self.assertEqual(order.total_cost(), 200)

if __name__ == "__main__":
    unittest.main()