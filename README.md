# 🛒 Local Store E-commerce Platform

A simple **Flask-based Local Store E-commerce Platform** built as part of the internship tasks at **Arithmatrix Technologies**.  
This application provides basic functionality of an online store with product listing, product details, and shopping cart operations.

---

## 🚀 Features

- **Product Listing Page**
  - Displays all available products with image, price, description, and stock status.

- **Product Detail View**
  - Individual product details (name, price, stock, and description).

- **Shopping Cart**
  - Add products to cart, remove products, and view total.
  - Cart is persisted during the session (via Flask session).

- **Backend APIs**
  - APIs for product retrieval and cart operations.

- **Validation & Feedback**
  - Input validation for cart operations.
  - Clear flash messages for actions (e.g., product added, removed, or out of stock).

---

## 🛠️ Tech Stack

- **Backend:** Flask (Python)
- **Database:** SQLite (via SQLAlchemy ORM)
- **Frontend:** HTML, Jinja2 Templates, Bootstrap (basic styling)
- **Session Management:** Flask session

---

## 📂 Project Structure

Local Store ECommerce/
│
├── app.py # Main Flask application
├── models.py # Database models (Product)
├── requirements.txt # Dependencies
│
├── templates/ # HTML templates
│ ├── index.html
│ ├── product_detail.html
│ └── cart.html
│
├── static/ # Static assets (CSS, JS, images if needed)
│
└── store.db # SQLite database (auto-created on first run)

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/local-store-ecommerce.git
cd local-store-ecommerce
2. Create Virtual Environment (Optional but Recommended)
bash
Copy code
python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Linux/Mac
3. Install Dependencies
bash
Copy code
pip install -r requirements.txt
4. Run the Application
bash
Copy code
python app.py
5. Access in Browser
Open http://127.0.0.1:5000/ in your browser.

📜 API Endpoints
Method	Endpoint	Description
GET	/	List all products
GET	/product/<id>	Get details of a specific product
GET	/add_to_cart/<id>	Add a product to the cart
GET	/remove_from_cart/<id>	Remove a product from the cart
GET	/cart	View cart and total

🎯 Deliverables
Flask application (app.py, models.py, templates, static files).

SQLite database (store.db) auto-created with seed sample products.

README with setup instructions.

Screenshots/demo of product listing, product detail, and cart.

✅ Sample Products (Seed Data)
Laptop – High performance laptop – ₹50,000 – Stock: 5

Headphones – Noise cancelling headphones – ₹3,000 – Stock: 10

Smartphone – Latest smartphone – ₹25,000 – Stock: 8

📌 Notes
This project is a learning-level implementation of an e-commerce store.

Features like checkout, payment gateway, and advanced inventory management are not included in this version.

 Developed by Deekshith
Internship Project – @Arithmatrix Technologies
---