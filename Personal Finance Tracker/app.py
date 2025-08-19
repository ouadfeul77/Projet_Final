from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# --- Database setup ---
def init_db():
    conn = sqlite3.connect("finance.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    type TEXT,
                    amount REAL
                )""")
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        t_type = request.form["type"]
        amount = float(request.form["amount"])
        conn = sqlite3.connect("finance.db")
        c = conn.cursor()
        c.execute("INSERT INTO transactions (type, amount) VALUES (?, ?)", (t_type, amount))
        conn.commit()
        conn.close()
        return redirect("/")

    conn = sqlite3.connect("finance.db")
    c = conn.cursor()
    c.execute("SELECT * FROM transactions")
    transactions = c.fetchall()

    income = sum([t[2] for t in transactions if t[1] == "income"])
    expense = sum([t[2] for t in transactions if t[1] == "expense"])
    balance = income - expense
    conn.close()

    return render_template("index.html", transactions=transactions,
                           income=income, expense=expense, balance=balance)

if __name__ == "__main__":
    app.run(debug=True)
