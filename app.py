from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/summary", methods=["POST"])
def summary():
    try:
        income = float(request.form.get("income", 0) or 0)
    except ValueError:
        income = 0.0

    categories = request.form.getlist("category")
    amounts = request.form.getlist("amount")

    expenses = {}
    for category, amount in zip(categories, amounts):
        category = category.strip()
        if not category:
            continue
        try:
            value = float(amount)
            if value > 0:
                expenses[category] = expenses.get(category, 0) + value
        except ValueError:
            pass

    total_expenses = sum(expenses.values())
    balance = income - total_expenses
    pct_remaining = (balance / income * 100) if income > 0 else 0

    return render_template(
        "summary.html",
        income=income,
        expenses=sorted(expenses.items()),
        total_expenses=total_expenses,
        balance=balance,
        pct_remaining=pct_remaining,
    )


if __name__ == "__main__":
    app.run(debug=True)
