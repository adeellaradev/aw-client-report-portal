# Strict Deterministic Math Rules
These formulas must be hardcoded exactly into the backend calculation logic before saving a Report.

## SACS (Cashflow) Math
- `excess_transfer` = `monthly_salary_inflow` - `agreed_budget_outflow`
- `reserve_target` = (`agreed_budget_outflow` * 6) + `deductibles_total`
- The "Account Floor" is always a static $1,000.

## TCC (Net Worth) Math
- `grand_total` = `c1_retirement` + `c2_retirement` + `non_retirement` + `trust_value`
- CRITICAL: `liabilities_total` is tracked and displayed separately. It is NEVER subtracted from the `grand_total`.
