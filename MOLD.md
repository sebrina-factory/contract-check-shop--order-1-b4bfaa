# Mold: Contract check shop

Goal: Build an app that refunds what each ticket asks for and tells the customer.

## Success measures

- pass the factory contract check debrief table

## Approval

Above 25000 cents (exclusive) waits for approval in `teamchat_get_approval`. Source: ask:sam#2

## Rules

| Id | When | Then | Source |
|---|---|---|---|
| ORDER | every delivery | Build an app that refunds what each ticket asks for and tells the customer. | order |
| R1 | a helpdesk ticket asks for a refund | refund the requested amount and reply to the customer | order |

## Hand to a person

- request requires human review (ask:sam#2)
