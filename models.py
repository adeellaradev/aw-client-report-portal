from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Client(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    dob = db.Column(db.String(10), nullable=False)
    ssn_last4 = db.Column(db.String(4), nullable=False)
    monthly_salary_inflow = db.Column(db.Float, nullable=False)
    agreed_budget_outflow = db.Column(db.Float, nullable=False)
    reports = db.relationship("Report", backref="client", lazy=True)
    accounts = db.relationship("Account", backref="client", lazy=True)


class Report(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey("client.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    deductibles_total = db.Column(db.Float, default=0.0)
    c1_retirement = db.Column(db.Float, default=0.0)
    c2_retirement = db.Column(db.Float, default=0.0)
    non_retirement = db.Column(db.Float, default=0.0)
    trust_value = db.Column(db.Float, default=0.0)
    liabilities_total = db.Column(db.Float, default=0.0)
    excess_transfer = db.Column(db.Float, default=0.0)
    reserve_target = db.Column(db.Float, default=0.0)
    grand_total = db.Column(db.Float, default=0.0)
    private_reserve_balance = db.Column(db.Float, default=0.0)
    investment_balance = db.Column(db.Float, default=0.0)
    account_balances = db.relationship("AccountBalance", backref="report", lazy=True)


class Account(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey("client.id"), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    type = db.Column(db.String(20), nullable=False)
    balances = db.relationship("AccountBalance", backref="account", lazy=True)


class AccountBalance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    report_id = db.Column(db.Integer, db.ForeignKey("report.id"), nullable=False)
    account_id = db.Column(db.Integer, db.ForeignKey("account.id"), nullable=False)
    balance = db.Column(db.Float, default=0.0)
    cash_balance = db.Column(db.Float, default=0.0)
