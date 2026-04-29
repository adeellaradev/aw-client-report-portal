# Tech Stack & Universal Rules
- Backend: Python (Flask)
- Database: SQLite (via SQLAlchemy or direct sqlite3, keep it minimal)
- Frontend: HTML + Tailwind CSS (via CDN)
- PDF Generation: WeasyPrint
- Rule 1: No AI slop. Write minimal, production-grade, DRY code. No long explanatory comments.
- Rule 2: No unnecessary abstractions.
- Rule 3: This is V1. NO external APIs (no Plaid, Schwab, or Canva). Manual data entry only.

# Database Schema (Minimal)
1. `Client`: id, name, dob, ssn_last4, monthly_salary_inflow, agreed_budget_outflow.
2. `Report`: id, client_id, created_at, deductibles_total, c1_retirement, c2_retirement, non_retirement, trust_value, liabilities_total, excess_transfer, reserve_target, grand_total.
