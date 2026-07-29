from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///store.db'
app.secret_key = 'mysecretkey123'
db = SQLAlchemy(app)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Integer, nullable=False)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100))
    product_name = db.Column(db.String(100))
    price = db.Column(db.Integer)
    address = db.Column(db.String(300))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/products')
def products_page():
    search = request.args.get('search')
    if search:
        products = Product.query.filter(Product.name.contains(search)).all()
    else:
        products = Product.query.all()
    return render_template('products.html', products=products)
@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    if 'username' not in session:
        return redirect(url_for('login_page'))
    if 'cart' not in session:
        session['cart'] = []
    cart = session['cart']
    cart.append(product_id)
    session['cart'] = cart
    return redirect(url_for('products_page'))

@app.route('/remove_from_cart/<int:product_id>')
def remove_from_cart(product_id):
    if 'cart' in session:
        cart = session['cart']
        if product_id in cart:
            cart.remove(product_id)
        session['cart'] = cart
    return redirect(url_for('cart_page'))

@app.route('/cart')
def cart_page():
    cart_items = []
    total = 0
    if 'cart' in session:
        for product_id in session['cart']:
            product = Product.query.get(product_id)
            if product:
                cart_items.append(product)
                total += product.price
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        address = request.form['address']
        username = session.get('username', 'Guest')
        if 'cart' in session:
            for product_id in session['cart']:
                product = Product.query.get(product_id)
                if product:
                    order = Order(username=username, product_name=product.name, price=product.price, address=address)
                    db.session.add(order)
            db.session.commit()
        session['cart'] = []
        return render_template('order_success.html')
    return render_template('checkout.html')
@app.route('/my_orders')
def my_orders():
    if 'username' not in session:
        return redirect(url_for('login_page'))
    orders = Order.query.filter_by(username=session['username']).all()
    return render_template('my_orders.html', orders=orders)

@app.route('/admin', methods=['GET', 'POST'])
def admin_panel():
    if request.method == 'POST':
        admin_password = request.form.get('admin_password')
        if admin_password == 'admin123':
            session['is_admin'] = True
        else:
            return "Wrong password!"
    if not session.get('is_admin'):
        return render_template('admin_login.html')
    products = Product.query.all()
    return render_template('admin.html', products=products)

@app.route('/admin/add', methods=['POST'])
def admin_add_product():
    name = request.form['name']
    price = request.form['price']
    image = request.form['image']
    new_product = Product(name=name, price=int(price), image=image)
    db.session.add(new_product)
    db.session.commit()
    return redirect(url_for('admin_panel'))
@app.route('/admin/delete/<int:product_id>')
def admin_delete_product(product_id):
    product = Product.query.get(product_id)
    if product:
        db.session.delete(product)
        db.session.commit()
    return redirect(url_for('admin_panel'))

@app.route('/admin/logout')
def admin_logout():
    session.pop('is_admin', None)
    return redirect(url_for('admin_panel'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        hashed_password = generate_password_hash(password)
        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login_page'))
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['username'] = username
            return redirect(url_for('products_page'))
        else:
            return "Invalid username or password"
    return render_template('login.html')
@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == "POST":
        username = request.form["username"].strip()
        new_password = request.form["new_password"]
        confirm_password = request.form["confirm_password"]
        if new_password != confirm_password:
           return "Passwords do not match!"

        user = User.query.filter_by(username=username).first()

        if user:
            user.password = generate_password_hash(new_password)
            db.session.commit()
            return redirect(url_for("login_page"))
        else:
            return "User not found!"

    return render_template("forgot_password.html")
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)