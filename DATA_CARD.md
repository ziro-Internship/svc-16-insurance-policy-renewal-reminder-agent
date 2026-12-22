
# Data Card – Day 4

## 1. Project Name

Insurance Policy Renewal Reminder Agent

## 2. What is this dataset?

This dataset contains 50 synthetic insurance customer records
created for the Insurance Policy Renewal Reminder Agent.

It represents fictional Indian insurance customers and their
policy information.

The dataset includes customer IDs, fictional names, Indian cities,
policy numbers, policy types, premium amounts, policy dates,
payment statuses and renewal information.

## 3. How was the data generated?

The dataset was generated using Python Faker and LLM-generated
insurance context.

LLM assistance was used to develop realistic Indian insurance
policy categories, renewal scenarios and payment-status options.

Python Faker with the en_IN locale was used to generate fictional
customer names, cities and email addresses.

Python randomization was used to assign policy details and
premium amounts.

A fixed random seed (42) was used for reproducibility.

No real customer information or actual insurance records were used.

## 4. Dataset Structure

File location: data/sample.json

File format: JSON

Data structure: One JSON collection containing customer records.

Total records: 50

Fields per record: 14

Total field values: 700

## 5. Fields Description

| Field | Description |
|---|---|
| customer_id | Unique synthetic customer ID |
| customer_name | Fictional Indian customer name |
| city | Indian city |
| policy_number | Synthetic insurance policy number |
| policy_type | Type of insurance policy |
| premium_amount_inr | Premium amount in Indian rupees |
| policy_start_date | Policy starting date |
| renewal_date | Policy renewal date |
| payment_status | Paid, Pending or Overdue |
| policy_status | Active or Lapsed |
| renewal_status | Upcoming or approaching renewal |
| renewal_scenario | Renewal reminder scenario |
| contact_email | Fictional email address |
| created_date | Synthetic record creation date |

## 6. Synthetic Data Confirmation

All customer names, IDs, policy numbers and email addresses
are fictional.

All records are generated for internship and testing purposes.

No real customer data, actual policy numbers or real insurance
company records are included.

## 7. Limitations

This dataset is synthetic and does not represent real insurance
customers.

Premium amounts are randomly selected from predefined values.

The renewal scenarios and payment statuses are simulated.

The dataset does not include actual insurance company rules,
verified customer contact information or real payment history.

## 8. Purpose

This dataset will be used to:

- Develop an insurance policy renewal reminder agent.
- Identify upcoming policy renewals.
- Check payment statuses.
- Search customer and policy information.
- Test reminder and notification workflows.
