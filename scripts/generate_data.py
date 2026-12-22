
import json
import random
from pathlib import Path
from datetime import date, timedelta
from faker import Faker

# Reproducible synthetic data
fake = Faker("en_IN")
Faker.seed(42)
random.seed(42)

# LLM-generated insurance context:
# These categories and scenarios were created with an LLM
# and are used by Faker to generate individual records.

policy_types = [
    "Health Insurance",
    "Life Insurance",
    "Motor Insurance",
    "Travel Insurance",
    "Home Insurance"
]

payment_statuses = ["Paid", "Pending", "Overdue"]
policy_statuses = ["Active", "Active", "Active", "Lapsed"]

renewal_scenarios = [
    "Renewal approaching",
    "Renewal due soon",
    "Renewal pending",
    "Renewal overdue"
]

base_date = date(2026, 12, 17)

records = []

for i in range(1, 51):

    renewal_date = base_date + timedelta(
        days=random.randint(1, 365)
    )

    start_date = renewal_date - timedelta(days=365)

    payment_status = random.choice(payment_statuses)

    days_left = (renewal_date - base_date).days

    if days_left <= 30:
        renewal_status = "Renewal due soon"
    elif days_left <= 90:
        renewal_status = "Renewal approaching"
    else:
        renewal_status = "Upcoming renewal"

    record = {
        "customer_id": f"C{i:04d}",
        "customer_name": fake.name(),
        "city": fake.city(),
        "policy_number": f"POL-2026-{i:04d}",
        "policy_type": random.choice(policy_types),
        "premium_amount_inr": random.choice(
            [5000, 7500, 10000, 12500, 15000, 20000, 25000]
        ),
        "policy_start_date": start_date.isoformat(),
        "renewal_date": renewal_date.isoformat(),
        "payment_status": payment_status,
        "policy_status": random.choice(policy_statuses),
        "renewal_status": renewal_status,
        "renewal_scenario": random.choice(renewal_scenarios),
        "contact_email": fake.email(),
        "created_date": base_date.isoformat()
    }

    records.append(record)

# Save JSON file inside the data folder
output_path = Path(__file__).resolve().parent.parent / "data" / "sample.json"
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(records, file, indent=4, ensure_ascii=False)

print("Synthetic insurance dataset generated successfully!")
print("Total records:", len(records))
print("Fields per record:", len(records[0]))
print("Output file:", output_path)
