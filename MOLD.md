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
| CHANGE-check-change-1 | from now on (overrides older rules where they differ) | From now on, post every refund in #approvals too. | change:check-change-1 |
| R2 | every refund | post the refund in approvals | change:check-change-1 |

## Hand to a person

- request requires human review (ask:sam#2)
