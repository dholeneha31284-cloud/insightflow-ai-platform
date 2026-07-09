import json
import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd
from faker import Faker
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate

fake = Faker("en_IN")
random.seed(42)
Faker.seed(42)

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_PATH = PROJECT_ROOT / "data" / "raw"
DOC_PATH = PROJECT_ROOT / "data" / "documents"

RAW_PATH.mkdir(parents=True, exist_ok=True)
DOC_PATH.mkdir(parents=True, exist_ok=True)

CUSTOMERS = 10000
PRODUCTS = 200
SUBSCRIPTIONS = 25000
PAYMENTS = 75000
SUPPORT = 8000
LOGS = 50000
API = 10000

def generate_customers():

    rows = []

    for cid in range(1, CUSTOMERS + 1):

        rows.append(
            {
                "customer_id": cid,
                "customer_name": fake.name(),
                "email": fake.email(),
                "phone": fake.phone_number(),
                "city": fake.city(),
                "state": fake.state(),
                "country": "India",
                "signup_date": fake.date_between(
                    start_date="-3y",
                    end_date="today"
                )
            }
        )

    df = pd.DataFrame(rows)

    df.to_csv(
        RAW_PATH / "customers.csv",
        index=False
    )

    print("customers.csv created")

PRODUCT_NAMES = [
    "Starter",
    "Basic",
    "Standard",
    "Professional",
    "Business",
    "Enterprise",
    "Premium",
    "Ultimate"
]

CATEGORIES = [
    "Streaming",
    "Cloud",
    "Security",
    "Analytics",
    "AI",
    "Storage"
]


def generate_products():

    rows = []

    for pid in range(1, PRODUCTS + 1):

        rows.append(
            {
                "product_id": pid,
                "product_name": random.choice(PRODUCT_NAMES),
                "category": random.choice(CATEGORIES),
                "monthly_price": random.choice(
                    [199, 299, 499, 699, 999, 1499]
                )
            }
        )

    pd.DataFrame(rows).to_csv(
        RAW_PATH / "products.csv",
        index=False
    )

    print("products.csv created")    



STATUS = ["Active", "Cancelled", "Expired", "Paused"]


def generate_subscriptions():

    rows = []

    for sid in range(1, SUBSCRIPTIONS + 1):

        customer_id = random.randint(1, CUSTOMERS)
        product_id = random.randint(1, PRODUCTS)

        start = fake.date_between(start_date="-2y", end_date="today")

        rows.append(
            {
                "subscription_id": sid,
                "customer_id": customer_id,
                "product_id": product_id,
                "status": random.choice(STATUS),
                "start_date": start,
                "end_date": start + timedelta(days=random.randint(30, 365))
            }
        )

    pd.DataFrame(rows).to_csv(
        RAW_PATH / "subscriptions.csv",
        index=False
    )

    print("subscriptions.csv created")


PAYMENT_STATUS = [
    "Success",
    "Failed",
    "Pending",
    "Refunded"
]


def generate_payments():

    rows = []

    for pid in range(1, PAYMENTS + 1):

        rows.append(
            {
                "payment_id": pid,
                "subscription_id": random.randint(1, SUBSCRIPTIONS),
                "amount": random.choice(
                    [199,299,499,699,999,1499]
                ),
                "payment_status": random.choice(PAYMENT_STATUS),
                "payment_date": fake.date_between(
                    start_date="-2y",
                    end_date="today"
                )
            }
        )

    pd.DataFrame(rows).to_csv(
        RAW_PATH / "payments.csv",
        index=False
    )

    print("payments.csv created")


ISSUES = [
    "Payment",
    "Login",
    "Refund",
    "Upgrade",
    "Downgrade",
    "Technical"
]

PRIORITY = [
    "Low",
    "Medium",
    "High"
]

TICKET_STATUS = [
    "Open",
    "Closed",
    "Resolved"
]


def generate_support():

    rows = []

    for tid in range(1, SUPPORT + 1):

        rows.append(
            {
                "ticket_id": tid,
                "customer_id": random.randint(1, CUSTOMERS),
                "issue_type": random.choice(ISSUES),
                "priority": random.choice(PRIORITY),
                "status": random.choice(TICKET_STATUS),
                "created_date": fake.date_between(
                    start_date="-1y",
                    end_date="today"
                )
            }
        )

    pd.DataFrame(rows).to_csv(
        RAW_PATH / "support_tickets.csv",
        index=False
    )

    print("support_tickets.csv created")


def main():

    print("Generating enterprise datasets...\n")

    generate_customers()
    generate_products()
    generate_subscriptions()
    generate_payments()
    generate_support()

    print("\nAll CSV datasets created successfully.")

LOG_LEVELS = ["INFO", "WARNING", "ERROR"]
SERVICES = [
    "payment-service",
    "subscription-service",
    "customer-service",
    "notification-service"
]


def generate_logs():

    logs = []

    for i in range(LOGS):

        logs.append({
            "log_id": i + 1,
            "timestamp": fake.iso8601(),
            "service": random.choice(SERVICES),
            "level": random.choice(LOG_LEVELS),
            "message": fake.sentence()
        })

    with open(
        RAW_PATH / "application_logs.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(logs, f, indent=4)

    print("application_logs.json created")

def generate_api():

    api = []

    for customer in range(1, API + 1):

        api.append({
            "customer_id": customer,
            "subscription_status": random.choice(
                ["Active", "Cancelled", "Paused"]
            ),
            "plan": random.choice(
                ["Basic", "Premium", "Enterprise"]
            ),
            "last_login": fake.iso8601()
        })

    with open(
        RAW_PATH / "api_response.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(api, f, indent=4)

    print("api_response.json created")



def main():

    print("Generating enterprise datasets...\n")

    generate_customers()
    generate_products()
    generate_subscriptions()
    generate_payments()
    generate_support()
    generate_logs()
    generate_api()

    print("\nAll datasets created successfully.")


if __name__ == "__main__":
    main()