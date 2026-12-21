# Agent design (Day 5)

## Graph

The Insurance Policy Renewal Reminder Agent uses LangGraph to manage customer requests, retrieve insurance policy information, prepare renewal reminders, and request human approval before performing important actions.

```mermaid
flowchart TD
    A([START]) --> B[Receive Customer Request]
    B --> C[Initialize Agent State]
    C --> D[Agent]
    D --> E{Need Tool?}

    E -->|Yes| F[Lookup Customer and Policy]
    F --> G[Check Policy Expiry]
    G --> H[Calculate Days to Expiry]
    H --> I[Prepare Renewal Reminder]

    E -->|Premium Request| J[Get Premium Information]
    E -->|Appointment Request| K[Check Appointment Slots]

    I --> L{Human Approval}
    L -->|Approved| M[Send Reminder]
    L -->|Rejected| N[Stop Action]

    K --> O{Human Approval}
    O -->|Approved| P[Book Appointment]
    O -->|Rejected| Q[Stop Booking]

    J --> R[Return Premium Details]
    M --> D
    N --> D
    P --> D
    Q --> D
    R --> D

    D --> S[Generate Final Response]
    S --> T([END])
```

## State

The agent state stores customer details, insurance policy information, messages, and approval status during workflow execution.

| Key | What it holds |
|---|---|
| messages | Customer and agent chat history |
| customer_id | Unique customer identification |
| customer_name | Customer name |
| policy_id | Unique insurance policy ID |
| policy_type | Health, Motor, or Life insurance |
| expiry_date | Insurance policy expiry date |
| days_to_expiry | Number of days remaining before expiry |
| premium_amount | Insurance premium amount |
| pending_action | Reminder or appointment action waiting for approval |
| reminder_message | Generated renewal reminder |
| approved | Human approval status (True/False/None) |
| request_type | Renewal, premium, or appointment request |
| final_response | Final response to the customer |

## Tools

The agent uses Python tools to retrieve policy information, calculate expiry dates, prepare reminders, and manage appointment requests.

| Tool | What it does | Needs approval? |
|---|---|---|
| lookup_customer | Searches customer information | No |
| get_policy_details | Retrieves insurance policy details | No |
| calculate_days_to_expiry | Calculates remaining policy days | No |
| get_premium_info | Retrieves premium information | No |
| draft_reminder | Prepares a renewal reminder message | No |
| send_reminder | Sends a reminder to the customer | Yes |
| check_appointment_slots | Checks available appointment slots | No |
| book_appointment | Confirms an appointment booking | Yes |

## Human approval points

Human approval is required before performing actions that directly affect customers.

1. **Sending Renewal Reminders:** The agent prepares a reminder message. A human must review and approve the message before it is sent to the customer.

2. **Booking Appointments:** The agent checks appointment availability and prepares the booking details. A human must approve the appointment before confirmation.

3. **Rejected Approval:** If a human rejects an action, the agent must stop that action and inform the customer. It must not execute the rejected action.

4. **Pending Approval:** If approval has not been received, the agent must wait and must not execute the action.

## What the agent must never do

1. Never make up customer information or insurance policy details.
2. Never generate false premium amounts or expiry dates.
3. Never send customer reminders without human approval.
4. Never book appointments without human approval.
5. Never share one customer's personal information with another customer.
6. Never perform unauthorized payments or policy changes.
7. Never expose confidential customer information.
8. Never execute a rejected or pending action.
9. Never assume missing information is correct.
10. Always validate customer and policy details before taking action.

**Expected Outcome:**

The agent should provide accurate insurance policy information, identify upcoming policy renewals, prepare reminders, and support appointment booking while maintaining human control over important customer-facing actions.