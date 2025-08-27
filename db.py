"""
db.py — MySQL database helpers for Bakery Management System
"""
import json
import mysql.connector
from mysql.connector import Error

def load_config(path="config.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def get_conn(cfg=None):
    if cfg is None:
        cfg = load_config()
    try:
        conn = mysql.connector.connect(
            host=cfg.get("host", "localhost"),
            user=cfg["user"],
            password=cfg["password"],
            database=cfg.get("database", "bakery_db"),
            port=cfg.get("port", 3306),
        )
        return conn
    except Error as e:
        print("DB connection error:", e)
        raise

def init_db():
    """Create database and tables if missing (requires user with CREATE privileges)."""
    cfg = load_config()
    root_conn = mysql.connector.connect(
        host=cfg.get("host", "localhost"),
        user=cfg["user"],
        password=cfg["password"],
        port=cfg.get("port", 3306),
    )
    cur = root_conn.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS bakery_db")
    cur.execute("USE bakery_db")
    # tables
    cur.execute(
        """CREATE TABLE IF NOT EXISTS items (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            price DECIMAL(10,2) NOT NULL,
            stock INT NOT NULL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS sales (
            id INT AUTO_INCREMENT PRIMARY KEY,
            item_id INT NOT NULL,
            qty INT NOT NULL,
            amount DECIMAL(10,2) NOT NULL,
            sold_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (item_id) REFERENCES items(id)
        )"""
    )
    cur.close()
    root_conn.close()

def add_item(name, price, stock):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO items (name, price, stock) VALUES (%s, %s, %s)", (name, price, stock))
    conn.commit()
    cur.close()
    conn.close()

def list_items():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, name, price, stock FROM items ORDER BY id")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def update_stock(item_id, delta):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE items SET stock = stock + %s WHERE id = %s", (delta, item_id))
    conn.commit()
    cur.close()
    conn.close()

def record_sale(item_id, qty):
    conn = get_conn()
    cur = conn.cursor()
    # get price
    cur.execute("SELECT price, stock FROM items WHERE id = %s", (item_id,))
    row = cur.fetchone()
    if not row:
        cur.close(); conn.close()
        raise ValueError("Item not found")
    price, stock = row
    if stock < qty:
        cur.close(); conn.close()
        raise ValueError("Insufficient stock")
    amount = float(price) * qty
    cur.execute("INSERT INTO sales (item_id, qty, amount) VALUES (%s, %s, %s)", (item_id, qty, amount))
    cur.execute("UPDATE items SET stock = stock - %s WHERE id = %s", (qty, item_id))
    conn.commit()
    cur.close()
    conn.close()

def daily_summary():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT DATE(sold_at) as day, COUNT(*) as num_sales, SUM(qty) as total_qty, SUM(amount) as revenue
        FROM sales
        GROUP BY DATE(sold_at)
        ORDER BY day DESC
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows
