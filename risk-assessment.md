# Cybersecurity risk assessment: fictional small retailer

## Scope and method
A fictional 15-person retailer uses cloud email, laptops and an online ordering system. No actual company was assessed. Assets, scores and owners are illustrative assumptions.

Likelihood and impact each range from 1 (low) to 5 (high). Inherent risk is likelihood × impact before treatment. Scores 15–25 are critical/high, 10–14 high, 5–9 medium and 1–4 low. Categories are illustrative rather than a universal standard.

| Risk | Likelihood | Impact | Inherent score | Proposed action |
|---|---:|---:|---:|---|
| Phishing causes account takeover | 4 | 5 | 20 | Phishing-resistant MFA; training |
| Backups fail during recovery | 3 | 5 | 15 | Offline backup; restore tests |
| Lost laptop exposes customer information | 3 | 4 | 12 | Device encryption and management |
| Shared privileged accounts obscure activity | 3 | 4 | 12 | Named accounts and access reviews |
| Unpatched system interrupts ordering | 3 | 3 | 9 | Asset inventory and patch schedule |

## Priorities and validation
Start with MFA and a tested backup restore, then device encryption and individual administrator accounts. Assign an owner and target date as in `risk-register.csv`. Verify completion with configuration evidence, a successful restore test and an access review. Reassess likelihood and impact after implementation; do not assume controls eliminate risk.

## Limitations
This is a practice exercise based on an invented scenario, not an audit, compliance certification or measured risk for an actual organization.
