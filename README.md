# AW Client Report Portal

A sleek, web-based CRM and reporting portal designed for wealth management professionals to track client details, manage financial accounts, and automatically generate SACS (Cashflow) and TCC (Net Worth) PDF reports.

## Features
- **Client Management:** Store and edit client details, including DOB, SSN, and monthly budget metrics.
- **Dynamic Accounts:** Track various accounts per client (C1 Retirement, C2 Retirement, Non-Retirement, Liabilities).
- **Automated Reporting:** Generate accurate financial snapshots.
- **PDF Generation:** Export visually appealing SACS and TCC PDF reports utilizing WeasyPrint.

## Tech Stack
- **Backend:** Python, Flask, SQLAlchemy (SQLite)
- **Frontend:** HTML, Tailwind CSS, Jinja2
- **PDF Engine:** WeasyPrint

## Local Setup

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd aw-client-report-portal
   ```

2. **Set up the virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python3 -m flask run --port 5050
   ```
   *The application will automatically initialize the local SQLite database (`instance/aw_portal.db`) on the first run.*

5. **Access the Portal:**
   Open your browser and navigate to `http://127.0.0.1:5050`.
