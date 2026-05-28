# 🛒 E-Commerce Shopping System

A Python-based E-Commerce Shopping Application built with Object-Oriented Programming (OOP), MySQL database, session-based authentication, and role-based access control (User / Admin).

---

## 🚀 Features

### 👤 User Features
- User Login (authenticated via MySQL `users` table)
- Browse All Products
- Search Products by Name
- Add to Cart
- View Cart
- Remove from Cart

### 🔐 Admin Features
- Admin Login (hardcoded credentials)
- Add Product
- Remove Product
- Browse All Products

---

## 🛠 Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- MySQL (via `mysql-connector-python`)
- UUID Session Management
- `python-dotenv` for environment variable management
- Git & GitHub

---

## 📂 Project Structure

```
Ecommerce-Shopping-System/
│── main.py              # CLI menus and entry point
│── shopping_app.py      # ShoppingApp class (core logic)
│── database.py          # MySQL connection and query execution
│── config.py            # DB config loaded from .env
│── requirements.txt
│── .gitignore
│── .env                 # Not committed (see setup below)
└── logs                 # Log output (not committed)
```

---

## ⚙️ Setup & Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd Ecommerce-Shopping-System
```

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root (this file is gitignored):

```env
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=your_database_name
```

### 5. Set Up MySQL Database

Run the following SQL to create the required tables:

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    password VARCHAR(100) NOT NULL
);

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    category VARCHAR(100),
    price DECIMAL(10, 2)
);

CREATE TABLE cart (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    product_id INT,
    quantity INT,
    FOREIGN KEY (product_id) REFERENCES products(id)
);
```

### 6. Run the App

```bash
python main.py
```

---

## 🔑 Credentials

### User Login
Stored in the MySQL `users` table. Insert a user directly:

```sql
INSERT INTO users (username, password) VALUES ('user1', 'password123');
```

### Admin Login

```
Username: admin
Password: admin123
```

> ⚠️ Admin credentials are currently hardcoded in `shopping_app.py`. Move them to `.env` for production use.

---

## 🗄️ Database Overview

| Table      | Description                        |
|------------|------------------------------------|
| `users`    | Registered user accounts           |
| `products` | Product catalog                    |
| `cart`     | Active cart items per user         |

---

## 📈 Future Improvements

- Hashed passwords (bcrypt)
- Move admin credentials to `.env`
- Checkout and order history
- Flask REST API
- Web or mobile frontend
- JWT Authentication
- Payment Gateway Integration

---

## 👨‍💻 Author

Saikat Ghosh
