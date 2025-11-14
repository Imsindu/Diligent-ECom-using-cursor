import csv
import sqlite3
from pathlib import Path


DATA_DIR = Path("data")
DB_PATH = Path("ecom.db")


def read_csv(filename):
    filepath = DATA_DIR / filename
    with filepath.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def coerce_types(records, schema_map):
    coerced = []
    for row in records:
        new_row = {}
        for key, caster in schema_map.items():
            value = row[key]
            new_row[key] = caster(value) if value != "" else None
        coerced.append(new_row)
    return coerced


def load_into_sqlite(customers, products, orders, order_items, payments):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    cur = conn.cursor()

    cur.executescript(
        """
        DROP TABLE IF EXISTS payments;
        DROP TABLE IF EXISTS order_items;
        DROP TABLE IF EXISTS orders;
        DROP TABLE IF EXISTS products;
        DROP TABLE IF EXISTS customers;

        CREATE TABLE customers (
            customer_id TEXT PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            loyalty_tier TEXT,
            created_at TEXT NOT NULL
        );

        CREATE TABLE products (
            product_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            active INTEGER NOT NULL CHECK (active IN (0, 1))
        );

        CREATE TABLE orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT NOT NULL,
            order_date TEXT NOT NULL,
            status TEXT NOT NULL,
            shipping_address TEXT NOT NULL,
            city TEXT NOT NULL,
            state TEXT NOT NULL,
            postal_code TEXT NOT NULL,
            country TEXT NOT NULL,
            total_amount REAL NOT NULL,
            FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
        );

        CREATE TABLE order_items (
            order_item_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            line_amount REAL NOT NULL,
            FOREIGN KEY(order_id) REFERENCES orders(order_id),
            FOREIGN KEY(product_id) REFERENCES products(product_id)
        );

        CREATE TABLE payments (
            payment_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            payment_date TEXT NOT NULL,
            payment_method TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY(order_id) REFERENCES orders(order_id)
        );
        """
    )

    cur.executemany(
        """
        INSERT INTO customers (
            customer_id, first_name, last_name, email, phone, loyalty_tier, created_at
        ) VALUES (
            :customer_id, :first_name, :last_name, :email, :phone, :loyalty_tier, :created_at
        );
        """,
        customers,
    )

    cur.executemany(
        """
        INSERT INTO products (
            product_id, name, category, price, active
        ) VALUES (
            :product_id, :name, :category, :price, :active
        );
        """,
        products,
    )

    cur.executemany(
        """
        INSERT INTO orders (
            order_id, customer_id, order_date, status, shipping_address,
            city, state, postal_code, country, total_amount
        ) VALUES (
            :order_id, :customer_id, :order_date, :status, :shipping_address,
            :city, :state, :postal_code, :country, :total_amount
        );
        """,
        orders,
    )

    cur.executemany(
        """
        INSERT INTO order_items (
            order_item_id, order_id, product_id, quantity, unit_price, line_amount
        ) VALUES (
            :order_item_id, :order_id, :product_id, :quantity, :unit_price, :line_amount
        );
        """,
        order_items,
    )

    cur.executemany(
        """
        INSERT INTO payments (
            payment_id, order_id, payment_date, payment_method, amount, currency, status
        ) VALUES (
            :payment_id, :order_id, :payment_date, :payment_method, :amount, :currency, :status
        );
        """,
        payments,
    )

    conn.commit()
    conn.close()


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    customers = read_csv("customers.csv")
    products = coerce_types(
        read_csv("products.csv"),
        {
            "product_id": str,
            "name": str,
            "category": str,
            "price": float,
            "active": int,
        },
    )
    orders = coerce_types(
        read_csv("orders.csv"),
        {
            "order_id": str,
            "customer_id": str,
            "order_date": str,
            "status": str,
            "shipping_address": str,
            "city": str,
            "state": str,
            "postal_code": str,
            "country": str,
            "total_amount": float,
        },
    )
    order_items = coerce_types(
        read_csv("order_items.csv"),
        {
            "order_item_id": str,
            "order_id": str,
            "product_id": str,
            "quantity": int,
            "unit_price": float,
            "line_amount": float,
        },
    )
    payments = coerce_types(
        read_csv("payments.csv"),
        {
            "payment_id": str,
            "order_id": str,
            "payment_date": str,
            "payment_method": str,
            "amount": float,
            "currency": str,
            "status": str,
        },
    )

    load_into_sqlite(customers, products, orders, order_items, payments)
    print(f"Loaded CSV datasets into SQLite DB at {DB_PATH}")


if __name__ == "__main__":
    main()

