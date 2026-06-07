from flask import Flask, render_template, request, redirect, send_file
import mysql.connector
import pandas as pd
import csv

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="psd",
    database="finance_db"
)

cursor = db.cursor()

@app.route('/')
def home():

    cursor.execute("SELECT * FROM transactions")
    transactions = cursor.fetchall()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM transactions
        WHERE type='Expense'
        GROUP BY category
    """)

    chart_data = cursor.fetchall()

    labels = [row[0] for row in chart_data]
    values = [float(row[1]) for row in chart_data]

    return render_template(
        'index.html',
        transactions=transactions,
        labels=labels,
        values=values
    )

@app.route('/add', methods=['GET','POST'])
def add():

    if request.method == 'POST':

        t_type = request.form['type']
        category = request.form['category']
        amount = request.form['amount']
        date = request.form['date']

        sql = """
        INSERT INTO transactions
        (type, category, amount, trans_date)
        VALUES (%s,%s,%s,%s)
        """

        cursor.execute(
            sql,
            (t_type, category, amount, date)
        )

        db.commit()

        return redirect('/')

    return render_template('add_transaction.html')

@app.route('/export')
def export():

    df = pd.read_sql(
        "SELECT * FROM transactions",
        db
    )

    file_name = "transactions.csv"

    df.to_csv(file_name,index=False)

    return send_file(
        file_name,
        as_attachment=True
    )

@app.route('/savings')
def savings():

    cursor.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Income'
    """)

    income = cursor.fetchone()[0] or 0

    cursor.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Expense'
    """)

    expense = cursor.fetchone()[0] or 0

    savings = income - expense

    goal = 50000

    progress = (savings/goal)*100 if goal else 0

    return render_template(
        'report.html',
        savings=savings,
        goal=goal,
        progress=progress
    )

if __name__ == "__main__":
    app.run(debug=True)