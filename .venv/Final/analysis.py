
""" Визуализация и анализ """

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import networkx as nx
from db import Database

def top_5_clients_by_orders():
    db = Database()
    clients = db.get_clients()
    orders = db.get_orders()
    df_orders = pd.DataFrame([
        {"client_id": o.client_id, "cost": o.total_cost()} for o in orders
    ])
    order_count = df_orders.groupby("client_id").size().reset_index(name="orders")
    client_names = {c.client_id: c.name for c in clients}
    order_count["client_name"] = order_count["client_id"].map(client_names)
    top5 = order_count.nlargest(5, "orders")
    plt.figure(figsize=(10, 6))
    sns.barplot(data=top5, x="client_name", y="orders")
    plt.title("Топ-5 клиентов")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def sales_trend():
    """ Отображает динамику ежедневных продаж во времени."""
    db = Database()
    orders = db.get_orders()
    df = pd.DataFrame([
        {"date": o.date, "cost": o.total_cost()} for o in orders
    ])
    df["date"] = pd.to_datetime(df["date"])
    df = df.groupby("date")["cost"].sum().resample("D").sum().fillna(0)
    plt.figure(figsize=(12, 6))
    df.plot(title="Динамика продаж по дням")
    plt.ylabel("Выручка")
    plt.xlabel("Дата")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def client_product_graph():
    """ Строит сетевую схему взаимосвязей между клиентами на основании общих приобретённых товаров"""
    db = Database()
    orders = db.get_orders()
    G = nx.Graph()
    client_products = {}
    for o in orders:
        if o.client_id not in client_products:
            client_products[o.client_id] = set()
        for p, _ in o.items:
            client_products[o.client_id].add(p.product_id)

    # Добавляем рёбра между клиентами, купившими одинаковые товары
    clients = list(client_products.keys())
    for i in range(len(clients)):
        for j in range(i + 1, len(clients)):
            common = client_products[clients[i]] & client_products[clients[j]]
            if len(common) > 0:
                G.add_edge(clients[i], clients[j], weight=len(common))

    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, node_color="lightblue", edge_color="grey", node_size=500, font_size=10)
    plt.title("Граф связей клиентов по товарам") # по идентичным товарам
    plt.show()