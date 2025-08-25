"""
Тесты для analysis
"""

import unittest
from unittest.mock import patch
from analysis import top_5_clients_by_orders, sales_trend, client_product_graph

class TestAnalysis(unittest.TestCase):
    @patch("analysis.plt.show")
    def test_top_5_clients_plot(self, mock_show):
        top_5_clients_by_orders()
        self.assertTrue(mock_show.called)

    @patch("analysis.plt.show")
    def test_sales_trend_plot(self, mock_show):
        sales_trend()
        self.assertTrue(mock_show.called)

    @patch("analysis.plt.show")
    def test_graph_plot(self, mock_show):
        client_product_graph()
        self.assertTrue(mock_show.called)

if __name__ == "__main__":
    unittest.main()