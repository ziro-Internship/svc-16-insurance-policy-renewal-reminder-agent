# DATA SCHEMA
## Project: Insurance Policy Renewal Reminder Agent

**Internship Task:** Day 3 – Synthetic Data Design  
**Date:** 18 December 2026  
**Project Type:** AI Agent

---

## 1. Project Overview

The Insurance Policy Renewal Reminder Agent is an AI-powered assistant designed to help customers manage their insurance policies and receive timely renewal reminders.

The agent helps customers:
- Store and manage insurance policy details.
- Track policy expiry dates.
- Receive renewal notifications.
- Check insurance premium details.
- Schedule appointments with insurance agents.

This document defines the database schema, including tables, fields, data types, relationships, and sample records.

## 2. Database Design

The database contains four main tables:

1. Customers
2. Policies
3. Reminders
4. Appointments

## 3. Table 1 – Customers

**Purpose:** Stores customer personal and contact information.

| Field Name | Data Type | Description |
|---|---|---|
| customer_id | VARCHAR(10) | Primary Key |
| full_name | VARCHAR(100) | Customer name |
| email | VARCHAR(100) | Email address |
| phone | VARCHAR(15) | Contact number |
| city | VARCHAR(50) | Customer city |
| created_at | DATETIME | Account creation date |

**Sample Data:**

| customer_id | full_name | email | phone | city |
|---|---|---|---|---|
| C001 | Ravi Kumar | ravi@example.com | 9876543210 | Hyderabad |
| C002 | Priya Sharma | priya@example.com | 9876543211 | Bengaluru |
| C003 | Arjun Reddy | arjun@example.com | 9876543212 | Chennai |

## 4. Table 2 – Policies

**Purpose:** Stores insurance policy information associated with customers.

| Field Name | Data Type | Description |
|---|---|---|
| policy_id | VARCHAR(10) | Primary Key |
| customer_id | VARCHAR(10) | Foreign Key |
| policy_number | VARCHAR(30) | Insurance policy number |
| policy_type | VARCHAR(30) | Health, Motor or Life |
| provider_name | VARCHAR(100) | Insurance company |
| start_date | DATE | Policy starting date |
| expiry_date | DATE | Policy expiry date |
| premium_amount | DECIMAL(10,2) | Premium amount in INR |
| payment_frequency | VARCHAR(20) | Monthly, Quarterly or Yearly |
| policy_status | VARCHAR(20) | Active, Expired or Pending |

**Sample Data:**

| policy_id | customer_id | policy_number | policy_type | provider_name | expiry_date | premium_amount | policy_status |
|---|---|---|---|---|---|---:|---|
| P001 | C001 | INS10001 | Health | ABC Insurance | 2026-12-25 | 15000.00 | Active |
| P002 | C002 | INS10002 | Motor | XYZ Insurance | 2027-01-15 | 8500.00 | Active |
| P003 | C003 | INS10003 | Life | Secure Life | 2026-12-20 | 12000.00 | Active |

## 5. Table 3 – Reminders

**Purpose:** Stores policy renewal reminder information and notification status.

| Field Name | Data Type | Description |
|---|---|---|
| reminder_id | VARCHAR(10) | Primary Key |
| policy_id | VARCHAR(10) | Foreign Key |
| reminder_date | DATE | Scheduled reminder date |
| reminder_type | VARCHAR(30) | Email, SMS or Notification |
| reminder_status | VARCHAR(20) | Scheduled, Sent or Failed |
| message | TEXT | Reminder message |
| sent_at | DATETIME | Actual notification time |

**Sample Data:**

| reminder_id | policy_id | reminder_date | reminder_type | reminder_status |
|---|---|---|---|---|
| R001 | P001 | 2026-12-18 | Email | Sent |
| R002 | P002 | 2027-01-08 | SMS | Scheduled |
| R003 | P003 | 2026-12-18 | Email | Scheduled |

## 6. Table 4 – Appointments

**Purpose:** Stores customer appointments with insurance agents.

| Field Name | Data Type | Description |
|---|---|---|
| appointment_id | VARCHAR(10) | Primary Key |
| customer_id | VARCHAR(10) | Foreign Key |
| policy_id | VARCHAR(10) | Foreign Key |
| agent_name | VARCHAR(100) | Insurance agent name |
| appointment_date | DATE | Appointment date |
| appointment_time | TIME | Appointment time |
| appointment_status | VARCHAR(20) | Booked, Completed or Cancelled |
| appointment_mode | VARCHAR(20) | Online or Offline |

**Sample Data:**

| appointment_id | customer_id | policy_id | agent_name | appointment_date | appointment_time | appointment_status |
|---|---|---|---|---|---|---|
| A001 | C001 | P001 | Suresh Kumar | 2026-12-20 | 10:00:00 | Booked |
| A002 | C002 | P002 | Anil Sharma | 2026-12-22 | 11:30:00 | Booked |
| A003 | C003 | P003 | Kiran Reddy | 2026-12-23 | 14:00:00 | Completed |

## 7. Relationships Between Tables

The database uses Primary Keys and Foreign Keys to connect the tables.

- Customers to Policies: One customer can have multiple policies.
- Policies to Reminders: One policy can have multiple reminders.
- Customers to Appointments: One customer can book multiple appointments.
- Policies to Appointments: One policy can be associated with multiple appointments.

### Relationship Structure

Customers → Policies → Reminders

Customers → Appointments ← Policies

### Primary Keys

- Customers: customer_id
- Policies: policy_id
- Reminders: reminder_id
- Appointments: appointment_id

### Foreign Keys

- Policies.customer_id references Customers.customer_id.
- Reminders.policy_id references Policies.policy_id.
- Appointments.customer_id references Customers.customer_id.
- Appointments.policy_id references Policies.policy_id.

## 8. Data Validation Rules

1. Customer ID must be unique.
2. Policy ID must be unique.
3. Every policy must belong to an existing customer.
4. Policy expiry date must be later than policy start date.
5. Premium amount must be greater than zero.
6. Reminder must belong to an existing policy.
7. Appointment must belong to an existing customer and policy.
8. Policy status must be Active, Expired or Pending.
9. Reminder status must be Scheduled, Sent or Failed.
10. Customer email and phone must follow valid formats.

## 9. How the AI Agent Uses This Data

The AI Agent uses these four tables to perform its tasks.

**Example 1: Policy Renewal Reminder**

Customer: Ravi Kumar

Policy Expiry Date: 25 December 2026

The agent checks the expiry date and identifies that the policy is approaching renewal.

It prepares a reminder for the customer.

**Example 2: Premium Information**

Customer asks: "What is my insurance premium?"

The agent retrieves the premium amount from the Policies table and provides the information.

**Example 3: Appointment Booking**

Customer asks: "I want to meet an insurance agent."

The agent checks the customer's policy and stores the appointment details in the Appointments table.

## 10. Synthetic Data Information

The sample records in this document are fictional and created only for development and testing purposes.

No real customer personal or financial information is used.

## 11. Conclusion

This database schema provides a structured foundation for the Insurance Policy Renewal Reminder Agent.

The four tables manage customers, insurance policies, renewal reminders, and appointments.

This schema can be extended in future development stages to support automated notifications, AI-powered customer assistance, and policy management.

---

**Day 3 Deliverable:** DATA_SCHEMA.md  
**Status:** Completed after review and Git commit.