import csv
import random
from datetime import datetime, timedelta
from pathlib import Path


DATA_DIR = Path("data")


def random_date(start_days_ago: int = 365, end_days_ago: int = 0) -> datetime:
    delta_days = random.randint(end_days_ago, start_days_ago)
    random_time = timedelta(
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59),
        seconds=random.randint(0, 59),
    )
    return datetime.now() - timedelta(days=delta_days) - random_time


def make_customers(count: int = 150):
    first_names = [
        "Ava",
        "Noah",
        "Liam",
        "Olivia",
        "Emma",
        "Mason",
        "Sophia",
        "Lucas",
        "Mia",
        "Ethan",
        "Harper",
        "Isabella",
        "Logan",
        "Amelia",
        "Elijah",
        "Evelyn",
        "James",
        "Abigail",
        "Benjamin",
        "Emily",
    ]
    last_names = [
        "Smith",
        "Johnson",
        "Williams",
        "Brown",
        "Jones",
        "Garcia",
        "Miller",
        "Davis",
        "Rodriguez",
        "Martinez",
        "Hernandez",
        "Lopez",
        "Gonzalez",
        "Wilson",
        "Anderson",
        "Thomas",
        "Taylor",
        "Moore",
        "Jackson",
        "Martin",
    ]
    tiers = ["Bronze", "Silver", "Gold", "Platinum"]

    customers = []
    for idx in range(1, count + 1):
        first = random.choice(first_names)
        last = random.choice(last_names)
        email = f"{first.lower()}.{last.lower()}{idx}@example.com"
        phone = f"+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}"
        created_at = random_date(900, 30).strftime("%Y-%m-%d %H:%M:%S")
        customers.append(
            {
                "customer_id": f"CUST{idx:04d}",
                "first_name": first,
                "last_name": last,
                "email": email,
                "phone": phone,
                "loyalty_tier": random.choices(tiers, weights=[50, 30, 15, 5])[0],
                "created_at": created_at,
            }
        )
    return customers


def make_products(count: int = 120):
    categories = {
        "Electronics": ["Wireless Headphones", "Bluetooth Speaker", "Smartwatch", "Fitness Tracker"],
        "Home": ["Air Purifier", "Espresso Machine", "Blender", "Robot Vacuum"],
        "Outdoors": ["Camping Tent", "Hiking Backpack", "Electric Scooter", "Portable Grill"],
        "Beauty": ["Skincare Set", "Hair Dryer", "Scented Candle Set", "Facial Steamer"],
        "Kids": ["STEM Toy Kit", "Building Block Set", "Board Game Bundle", "Storybook Collection"],
    }
    all_products = []
    idx = 1
    while len(all_products) < count:
        for category, names in categories.items():
            for name in names:
                if len(all_products) >= count:
                    break
                price = round(random.uniform(15, 750), 2)
                all_products.append(
                    {
                        "product_id": f"PRD{idx:04d}",
                        "name": name,
                        "category": category,
                        "price": price,
                        "active": random.choices([1, 0], weights=[90, 10])[0],
                    }
                )
                idx += 1
    random.shuffle(all_products)
    return all_products[:count]


def make_orders(customers, count: int = 160):
    statuses = ["Pending", "Processing", "Shipped", "Delivered", "Cancelled"]
    orders = []
    for idx in range(1, count + 1):
        customer = random.choice(customers)
        order_datetime = random_date(365, 1)
        orders.append(
            {
                "order_id": f"ORD{idx:04d}",
                "customer_id": customer["customer_id"],
                "order_date": order_datetime.strftime("%Y-%m-%d %H:%M:%S"),
                "status": random.choices(statuses, weights=[10, 20, 35, 30, 5])[0],
                "shipping_address": f"{random.randint(100, 9999)} {random.choice(['Elm','Oak','Pine','Maple','Cedar'])} St",
                "city": random.choice(["Austin", "Seattle", "Denver", "Chicago", "Boston", "Phoenix", "Atlanta"]),
                "state": random.choice(["TX", "WA", "CO", "IL", "MA", "AZ", "GA"]),
                "postal_code": f"{random.randint(10000, 99999)}",
                "country": "USA",
                "total_amount": 0.0,  # placeholder, updated later
            }
        )
    return orders


def make_order_items(orders, products, min_items=1, max_items=5):
    order_items = []
    for order in orders:
        items_in_order = random.randint(min_items, max_items)
        selected_products = random.sample(products, items_in_order)
        order_total = 0.0
        for item_idx, product in enumerate(selected_products, start=1):
            quantity = random.randint(1, 4)
            unit_price = product["price"]
            line_amount = round(unit_price * quantity, 2)
            order_total += line_amount
            order_items.append(
                {
                    "order_item_id": f"OI{len(order_items)+1:06d}",
                    "order_id": order["order_id"],
                    "product_id": product["product_id"],
                    "quantity": quantity,
                    "unit_price": unit_price,
                    "line_amount": line_amount,
                }
            )
        order["total_amount"] = round(order_total, 2)
    return order_items


def make_payments(orders):
    methods = ["Credit Card", "Debit Card", "PayPal", "Gift Card", "Bank Transfer"]
    statuses = ["Completed", "Completed", "Completed", "Pending", "Failed"]
    payments = []
    for idx, order in enumerate(orders, start=1):
        payment_date = datetime.strptime(order["order_date"], "%Y-%m-%d %H:%M:%S") + timedelta(hours=random.randint(1, 72))
        payments.append(
            {
                "payment_id": f"PAY{idx:04d}",
                "order_id": order["order_id"],
                "payment_date": payment_date.strftime("%Y-%m-%d %H:%M:%S"),
                "payment_method": random.choice(methods),
                "amount": order["total_amount"],
                "currency": "USD",
                "status": random.choices(statuses, weights=[70, 10, 10, 8, 2])[0],
            }
        )
    return payments


def write_csv(filename, fieldnames, data):
    filepath = DATA_DIR / filename
    with filepath.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    return filepath


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    customers = make_customers()
    products = make_products()
    orders = make_orders(customers)
    order_items = make_order_items(orders, products)
    payments = make_payments(orders)

    write_csv(
        "customers.csv",
        ["customer_id", "first_name", "last_name", "email", "phone", "loyalty_tier", "created_at"],
        customers,
    )
    write_csv(
        "products.csv",
        ["product_id", "name", "category", "price", "active"],
        products,
    )
    write_csv(
        "orders.csv",
        [
            "order_id",
            "customer_id",
            "order_date",
            "status",
            "shipping_address",
            "city",
            "state",
            "postal_code",
            "country",
            "total_amount",
        ],
        orders,
    )
    write_csv(
        "order_items.csv",
        ["order_item_id", "order_id", "product_id", "quantity", "unit_price", "line_amount"],
        order_items,
    )
    write_csv(
        "payments.csv",
        ["payment_id", "order_id", "payment_date", "payment_method", "amount", "currency", "status"],
        payments,
    )
    print(f"Generated datasets under {DATA_DIR}")


if __name__ == "__main__":
    main()

