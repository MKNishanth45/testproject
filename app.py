
from flask import Flask, request, redirect

app = Flask(__name__)

expenses = []


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()

        try:
            amount = float(amount)

            if amount <= 0:
                return redirect("/")

            if category and description:

                expense = {
                    "amount": amount,
                    "category": category,
                    "description": description
                }

                expenses.append(expense)

        except ValueError:
            return redirect("/")

        return redirect("/")

    items = ""

    for expense in expenses:
        items += f"""
        <li>
            Rs. {expense['amount']:.2f} -
            {expense['category']} -
            {expense['description']}
        </li>
        """

    total = sum(expense["amount"] for expense in expenses)

    return f"""
    <html>
    <head>
        <title>Expense Tracker</title>
    </head>

    <body style="font-family:Arial; margin:40px">

        <h1>Expense Tracker - Version 2</h1>
       <p>Welcome! Manage your daily expenses easily.</p>
        <h2>Add Expense</h2>

        <form method="post">

            <input type="number"
                   name="amount"
                   placeholder="Enter amount"
                   min="0.01"
                   step="0.01"
                   required>

            <br><br>

            <input name="category"
                   placeholder="Enter category"
                   required>

            <br><br>

            <input name="description"
                   placeholder="Enter description"
                   required>

            <br><br>

            <button type="submit">Add Expense</button>

        </form>

        <h2>My Expenses</h2>

        <ul>
            {items}
        </ul>

        <h2>Total Expenses</h2>

        <h3>Rs. {total:.2f}</h3>

    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
