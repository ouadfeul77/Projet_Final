from flask import Flask, render_template, redirect, url_for, request, session
from flask_login import LoginManager, login_user, login_required, logout_user, UserMixin, current_user
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from collections import Counter
import os

# --- App setup ---
app = Flask(__name__)
app.secret_key = "your_secret_key"

# --- Flask-Login setup ---
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# --- Database paths ---
BASE_DIR = r"D:\Projet_Final\E-Comerce"
PRODUCT_DB = os.path.join(BASE_DIR, "products.db")
USER_DB = os.path.join(BASE_DIR, "users.db")

# --- User class ---
class User(UserMixin):
    def __init__(self, id_, username, password):
        self.id = id_
        self.username = username
        self.password = password

@login_manager.user_loader
def load_user(user_id):
    conn = sqlite3.connect(USER_DB)
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE id=?", (user_id,))
    user = cur.fetchone()
    conn.close()
    if user:
        return User(user[0], user[1], user[2])
    return None

# --- Home page / Product listing ---
@app.route('/')
def index():
    conn = sqlite3.connect(PRODUCT_DB)
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    products = cur.fetchall()
    conn.close()
    return render_template('index.html', products=products)

# --- Single product page ---
@app.route('/product/<int:product_id>')
def product(product_id):
    conn = sqlite3.connect(PRODUCT_DB)
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE id=?", (product_id,))
    product = cur.fetchone()
    conn.close()
    return render_template('product.html', product=product)

# --- Add to cart ---
@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    if 'cart' not in session:
        session['cart'] = []
    session['cart'].append(product_id)
    session.modified = True
    return redirect(url_for('cart'))

# --- Remove item from cart ---
@app.route('/remove_from_cart/<int:product_id>')
def remove_from_cart(product_id):
    if 'cart' in session:
        session['cart'] = [pid for pid in session['cart'] if pid != product_id]
        session.modified = True
    return redirect(url_for('cart'))

# --- Update quantities in cart ---
@app.route('/update_cart', methods=['POST'])
def update_cart():
    if 'cart' in session:
        new_cart = []
        for product_id, qty in request.form.items():
            try:
                pid = int(product_id)
                quantity = int(qty)
                if quantity > 0:
                    new_cart.extend([pid] * quantity)
            except ValueError:
                continue
        session['cart'] = new_cart
        session.modified = True
    return redirect(url_for('cart'))

# --- Cart page ---
@app.route('/cart')
def cart():
    cart = session.get('cart', [])
    conn = sqlite3.connect(PRODUCT_DB)
    cur = conn.cursor()
    products = []

    # Count quantities
    product_counts = Counter(cart)

    for product_id, qty in product_counts.items():
        cur.execute("SELECT * FROM products WHERE id=?", (product_id,))
        product = cur.fetchone()
        if product:
            products.append({
                "id": product[0],
                "name": product[1],
                "price": product[2],
                "description": product[3],
                "quantity": qty,
                "total": product[2] * qty
            })
    conn.close()

    # Compute total cart value
    total_price = sum(p['total'] for p in products)
    return render_template('cart.html', products=products, total_price=total_price)

# --- User registration ---
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])
        conn = sqlite3.connect(USER_DB)
        cur = conn.cursor()
        cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()
        return redirect(url_for('login'))
    return render_template('register.html')

# --- User login ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = sqlite3.connect(USER_DB)
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=?", (username,))
        user = cur.fetchone()
        conn.close()
        if user and check_password_hash(user[2], password):
            login_user(User(user[0], user[1], user[2]))
            return redirect(url_for('index'))
    return render_template('login.html')

# --- Logout ---
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

# --- Run app ---
if __name__ == "__main__":
    app.run(debug=True)
