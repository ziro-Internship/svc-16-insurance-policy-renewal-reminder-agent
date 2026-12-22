
# Data Card (Day 4)

- **What:** Synthetic insurance customer records for the Insurance Policy Renewal Reminder Agent. The dataset contains customer IDs, fictional names, Indian cities, amounts in INR, statuses, and creation dates.

- **How made:** Generated using Python script `scripts/generate_data.py` with Faker (`en_IN`, seed 42). No LLM was used.

- **Rows:** `sample.json` – 50 records, 6 fields per record. One JSON collection is used.

- **Real data?** No. Every name, number and record is fake. No real customer information is used.

- **Known gaps:** The dataset does not contain actual policy numbers, policy types, renewal dates, premium due dates, payment history, or customer contact details. Real insurance data would contain these details.
