# UI & PDF Visual Requirements
The PDFs must use strict, fixed-width CSS (Flexbox/Grid) so the layout NEVER breaks regardless of number size. WeasyPrint will convert these HTML templates to PDF.

## SACS Layout (Fixed Bubbles)
- Must feature three main circular components connected by arrows:
  1. Green Circle: Inflow (Client Salary)
  2. Red Circle: Outflow (Agreed Budget)
  3. Blue Circle: Private Reserve (Excess Transfer)

## TCC Layout (Quadrants)
- Grid layout with distinct gray boundary boxes.
- Top Left: Client 1 Retirement Accounts.
- Top Right: Client 2 Retirement Accounts.
- Center/Bottom: Trust Value & Non-Retirement Accounts.
- Separate Bottom Section: Liabilities (explicitly distinct from the net worth total).
