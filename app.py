from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import db, Product

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///store.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your_secret_key'

db.init_app(app)

# -----------------------------
# Initialize database & seed products
# -----------------------------
with app.app_context():
    db.create_all()
    if not Product.query.first():
        sample_products = [
            Product(name='Laptop', description='High performance laptop', price=50000, stock=5, image_url='https://via.placeholder.com/150'),
            Product(name='Headphones', description='Noise cancelling headphones', price=3000, stock=10, image_url='https://via.placeholder.com/150'),
            Product(name='Smartphone', description='Latest smartphone', price=25000, stock=8, image_url='https://via.placeholder.com/150'),
        ]
        db.session.add_all(sample_products)
        db.session.commit()

# -----------------------------
# Routes
# -----------------------------

# Home / Product Listing
@app.route('/')
def index():
    products = Product.query.all()
    return render_template('index.html', products=products)

# Product Detail
@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('product_detail.html', product=product)

# Add to Cart
@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    product = Product.query.get_or_404(product_id)
    if product.stock <= 0:
        flash('Product out of stock!', 'danger')
        return redirect(url_for('index'))

    cart = session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    session['cart'] = cart
    flash('Product added to cart!', 'success')
    return redirect(request.referrer)

# Remove from Cart
@app.route('/remove_from_cart/<int:product_id>')
def remove_from_cart(product_id):
    cart = session.get('cart', {})
    cart.pop(str(product_id), None)
    session['cart'] = cart
    flash('Product removed from cart', 'info')
    return redirect(url_for('view_cart'))

# View Cart
@app.route('/cart')
def view_cart():
    cart = session.get('cart', {})
    products = []
    total = 0
    for product_id, quantity in cart.items():
        product = Product.query.get(int(product_id))
        if product:
            products.append({'product': product, 'quantity': quantity})
            total += product.price * quantity
    return render_template('cart.html', products=products, total=total)

# -----------------------------
# Run App
# -----------------------------
if __name__ == '__main__':
    app.run(debug=True)
