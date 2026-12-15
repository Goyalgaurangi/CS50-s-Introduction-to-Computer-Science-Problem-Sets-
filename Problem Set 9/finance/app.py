
import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

app = Flask(__name__)

app.jinja_env.filters["usd"] = usd

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///finance.db")

# Create transactions table if it does not already exist
db.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        symbol TEXT NOT NULL,
        shares INTEGER NOT NULL,
        price NUMERIC NOT NULL,
        type TEXT NOT NULL,
        transacted TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")


@app.after_request
def after_request(response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""

    user_id = session["user_id"]

    stocks = db.execute("""
        SELECT symbol, SUM(shares) AS total_shares
        FROM transactions
        WHERE user_id = ?
        GROUP BY symbol
        HAVING total_shares > 0
    """, user_id)

    portfolio = []
    grand_total = 0

    for stock in stocks:
        quote = lookup(stock["symbol"])

        if quote is None:
            continue

        shares = stock["total_shares"]
        price = quote["price"]
        total = shares * price

        portfolio.append({
            "symbol": stock["symbol"],
            "shares": shares,
            "price": price,
            "total": total
        })

        grand_total += total

    cash = db.execute(
        "SELECT cash FROM users WHERE id = ?", user_id
    )[0]["cash"]

    grand_total += cash

    return render_template(
        "index.html",
        portfolio=portfolio,
        cash=cash,
        grand_total=grand_total
    )


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""

    if request.method == "POST":

        symbol = request.form.get("symbol")
        shares = request.form.get("shares")

        if not symbol:
            return apology("must provide stock symbol")

        if not shares or not shares.isdigit() or int(shares) <= 0:
            return apology("shares must be a positive integer")

        stock = lookup(symbol)

        if stock is None:
            return apology("invalid stock symbol")

        shares = int(shares)
        price = stock["price"]
        total_cost = shares * price

        user_id = session["user_id"]

        cash = db.execute(
            "SELECT cash FROM users WHERE id = ?", user_id
        )[0]["cash"]

        if total_cost > cash:
            return apology("not enough cash")

        db.execute(
            "UPDATE users SET cash = cash - ? WHERE id = ?",
            total_cost, user_id
        )

        db.execute("""
            INSERT INTO transactions
            (user_id, symbol, shares, price, type)
            VALUES (?, ?, ?, ?, ?)
        """, user_id, stock["symbol"], shares, price, "BUY")

        flash("Stock purchased successfully!")
        return redirect("/")

    return render_template("buy.html")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""

    transactions = db.execute("""
        SELECT type, symbol, shares, price, transacted
        FROM transactions
        WHERE user_id = ?
        ORDER BY id DESC
    """, session["user_id"])

    return render_template("history.html", transactions=transactions)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    session.clear()

    if request.method == "POST":

        if not request.form.get("username"):
            return apology("must provide username", 403)

        elif not request.form.get("password"):
            return apology("must provide password", 403)

        rows = db.execute(
            "SELECT * FROM users WHERE username = ?",
            request.form.get("username")
        )

        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        session["user_id"] = rows[0]["id"]

        return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    session.clear()
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote"""

    if request.method == "POST":

        symbol = request.form.get("symbol")

        if not symbol:
            return apology("must provide stock symbol")

        stock = lookup(symbol)

        if stock is None:
            return apology("invalid stock symbol")

        return render_template("quoted.html", stock=stock)

    return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        if not username:
            return apology("must provide username")

        if not password:
            return apology("must provide password")

        if not confirmation:
            return apology("must confirm password")

        if password != confirmation:
            return apology("passwords do not match")

        existing = db.execute(
            "SELECT * FROM users WHERE username = ?", username
        )

        if len(existing) > 0:
            return apology("username already exists")

        password_hash = generate_password_hash(password)

        db.execute(
            "INSERT INTO users (username, hash) VALUES (?, ?)",
            username, password_hash
        )

        flash("Registered successfully! Please log in.")
        return redirect("/login")

    return render_template("register.html")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""

    user_id = session["user_id"]

    stocks = db.execute("""
        SELECT symbol, SUM(shares) AS total_shares
        FROM transactions
        WHERE user_id = ?
        GROUP BY symbol
        HAVING total_shares > 0
    """, user_id)

    if request.method == "POST":

        symbol = request.form.get("symbol")
        shares = request.form.get("shares")

        if not symbol:
            return apology("must select a stock")

        if not shares or not shares.isdigit() or int(shares) <= 0:
            return apology("shares must be a positive integer")

        shares = int(shares)

        owned = db.execute("""
            SELECT SUM(shares) AS total_shares
            FROM transactions
            WHERE user_id = ? AND symbol = ?
        """, user_id, symbol)

        if not owned or owned[0]["total_shares"] is None:
            return apology("you do not own this stock")

        if shares > owned[0]["total_shares"]:
            return apology("not enough shares")

        stock = lookup(symbol)

        if stock is None:
            return apology("invalid stock symbol")

        price = stock["price"]
        total = shares * price

        db.execute(
            "UPDATE users SET cash = cash + ? WHERE id = ?",
            total, user_id
        )

        db.execute("""
            INSERT INTO transactions
            (user_id, symbol, shares, price, type)
            VALUES (?, ?, ?, ?, ?)
        """, user_id, symbol, -shares, price, "SELL")

        flash("Stock sold successfully!")
        return redirect("/")

    return render_template("sell.html", stocks=stocks)


@app.route("/add_cash", methods=["GET", "POST"])
@login_required
def add_cash():
    """Add cash to account"""

    if request.method == "POST":

        amount = request.form.get("amount")

        try:
            amount = float(amount)
        except (TypeError, ValueError):
            return apology("enter a valid amount")

        if amount <= 0:
            return apology("amount must be greater than zero")

        db.execute(
            "UPDATE users SET cash = cash + ? WHERE id = ?",
            amount, session["user_id"]
        )

        flash("Cash added successfully!")
        return redirect("/")

    return render_template("add_cash.html")
