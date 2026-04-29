import os
import weasyprint
from flask import Flask, render_template, request, redirect, url_for, Response
from models import db, Client, Report, Account, AccountBalance

app = Flask(__name__)

# Fetch database URL from environment, fallback to local SQLite
db_url = os.environ.get("POSTGRES_URL", "sqlite:///aw_portal.db")
if db_url.startswith("postgres://"):
    db_url = db_url.replace("postgres://", "postgresql://", 1)

app.config["SQLALCHEMY_DATABASE_URI"] = db_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.template_filter("money")
def money_filter(v):
    return "${:,.2f}".format(v)


@app.route("/")
def dashboard():
    clients = Client.query.order_by(Client.name).all()
    return render_template("dashboard.html", clients=clients)


@app.route("/clients/new", methods=["GET", "POST"])
def new_client():
    if request.method == "POST":
        client = Client(
            name=request.form["name"],
            dob=request.form["dob"],
            ssn_last4=request.form["ssn_last4"],
            monthly_salary_inflow=float(request.form["monthly_salary_inflow"]),
            agreed_budget_outflow=float(request.form["agreed_budget_outflow"]),
        )
        db.session.add(client)
        db.session.commit()
        return redirect(url_for("dashboard"))
    return render_template("new_client.html")


@app.route("/clients/<int:client_id>/edit", methods=["GET", "POST"])
def edit_client(client_id):
    client = Client.query.get_or_404(client_id)
    if request.method == "POST":
        client.name = request.form["name"]
        client.dob = request.form["dob"]
        client.ssn_last4 = request.form["ssn_last4"]
        client.monthly_salary_inflow = float(request.form["monthly_salary_inflow"])
        client.agreed_budget_outflow = float(request.form["agreed_budget_outflow"])
        db.session.commit()
        return redirect(url_for("dashboard"))
    return render_template("edit_client.html", client=client)


@app.route("/clients/<int:client_id>/accounts", methods=["GET", "POST"])
def manage_accounts(client_id):
    client = Client.query.get_or_404(client_id)
    if request.method == "POST":
        db.session.add(Account(
            client_id=client.id,
            name=request.form["name"],
            type=request.form["type"],
        ))
        db.session.commit()
        return redirect(url_for("manage_accounts", client_id=client_id))
    return render_template("manage_accounts.html", client=client)


@app.route("/report/new/<int:client_id>", methods=["GET", "POST"])
def new_report(client_id):
    client = Client.query.get_or_404(client_id)
    if request.method == "POST":
        f = request.form
        tv = float(f["trust_value"])
        dt = float(f["deductibles_total"])
        report = Report(
            client_id=client.id,
            trust_value=tv,
            deductibles_total=dt,
            private_reserve_balance=float(f["private_reserve_balance"]),
            investment_balance=float(f["investment_balance"]),
            excess_transfer=client.monthly_salary_inflow - client.agreed_budget_outflow,
            reserve_target=(client.agreed_budget_outflow * 6) + dt,
        )
        db.session.add(report)
        db.session.flush()

        sums = {"c1_retirement": 0.0, "c2_retirement": 0.0, "non_retirement": 0.0, "liability": 0.0}
        for acct in client.accounts:
            bal = float(f.get(f"balance_{acct.id}", 0))
            cash = float(f.get(f"cash_{acct.id}", 0))
            db.session.add(AccountBalance(
                report_id=report.id, account_id=acct.id,
                balance=bal, cash_balance=cash,
            ))
            sums[acct.type] = sums.get(acct.type, 0.0) + bal

        report.c1_retirement = sums["c1_retirement"]
        report.c2_retirement = sums["c2_retirement"]
        report.non_retirement = sums["non_retirement"]
        report.liabilities_total = sums["liability"]
        report.grand_total = sums["c1_retirement"] + sums["c2_retirement"] + sums["non_retirement"] + tv
        db.session.commit()
        return redirect(url_for("dashboard"))
    return render_template("new_report.html", client=client)


@app.route("/report/<int:report_id>/pdf/sacs")
def pdf_sacs(report_id):
    report = Report.query.get_or_404(report_id)
    html = render_template("pdf_sacs.html", report=report, client=report.client)
    pdf = weasyprint.HTML(string=html).write_pdf()
    return Response(pdf, mimetype="application/pdf",
                    headers={"Content-Disposition": f"inline; filename=sacs_{report_id}.pdf"})


@app.route("/report/<int:report_id>/pdf/tcc")
def pdf_tcc(report_id):
    report = Report.query.get_or_404(report_id)
    balances = AccountBalance.query.filter_by(report_id=report_id).all()
    by_type = {
        "c1":          [b for b in balances if b.account.type == "c1_retirement"],
        "c2":          [b for b in balances if b.account.type == "c2_retirement"],
        "nr":          [b for b in balances if b.account.type == "non_retirement"],
        "liabilities": [b for b in balances if b.account.type == "liability"],
    }
    nr = by_type["nr"]
    mid = (len(nr) + 1) // 2
    html = render_template("pdf_tcc.html", report=report, client=report.client,
                           by_type=by_type, nr_left=nr[:mid], nr_right=nr[mid:])
    pdf = weasyprint.HTML(string=html).write_pdf()
    return Response(pdf, mimetype="application/pdf",
                    headers={"Content-Disposition": f"inline; filename=tcc_{report_id}.pdf"})
