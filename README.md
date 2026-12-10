# 🛒 E-Commerce Management System

A console-based E-Commerce Management System developed using Python and Object-Oriented Programming (OOP) principles.

The project provides separate functionalities for administrators and customers, including product management, user authentication, shopping cart operations, and order processing.

## 📌 Project Overview

The E-Commerce Management System is designed to simulate a simple online shopping platform.

Users can register and log in as customers, while administrators can manage products, categories, customers, and orders.

Data is stored in JSON files, allowing the application to save and retrieve information.

## 🚀 Features

### 👨‍💼 Admin Panel
- View all products
- Add new products
- Update product information
- Delete products
- View categories
- Add, update, and delete categories
- View all orders
- Update order statuses
- View customers
- Block and unblock customers
- View system statistics

### 🛍️ Customer Panel
- Register and log in
- Browse available products
- Search for products
- View categories
- Add products to shopping cart
- View shopping cart
- Remove products from cart
- Clear shopping cart
- Complete orders
- View personal orders
- Cancel orders
- View profile information

### 🔐 Authentication and Security
- Password hashing using SHA-256
- Random salt generation using `secrets`
- Email validation
- Password strength validation
- Duplicate email prevention
- Blocked account protection

### 📦 Order Management
- Create orders
- Calculate order totals
- Validate product stock
- Automatically decrease stock after checkout
- Restore stock when an eligible order is cancelled
- Manage order statuses

## 🛠️ Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- `hashlib`
- `secrets`
- `datetime`
- `re`
- `pathlib`

## 📁 Project Structure

```text
E-Commerce-System/
│
├── main.py
│
├── database/
│   ├── users.json
│   ├── products.json
│   ├── categories.json
│   ├── orders.json
│   └── carts.json
│
├── models/
│   ├── user.py
│   ├── admin.py
│   ├── customer.py
│   ├── product.py
│   ├── category.py
│   ├── cart.py
│   ├── order.py
│   └── order_item.py
│
├── services/
│   ├── auth_service.py
│   ├── product_service.py
│   ├── category_service.py
│   ├── cart_service.py
│   ├── order_service.py
│   └── user_service.py
│
├── repositories/
│   └── jsonRepo.py
│
├── utils/
│   ├── validators.py
│   └── helpers.py
│
├── exceptions/
│   └── custom_exceptions.py
│
└── README.md
```

## ⚙️ Installation and Execution

**1. Clone or download the project.**

**2. Open the project folder in your terminal.**

**3. Run the application:**

```bash
python main.py
```

The application automatically creates the initial administrator account and sample categories and products when the database is empty.

## 🔑 Default Admin Account

| Field | Value |
|---|---|
| Email | admin@example.com |
| Password | Admin123 |
| Role | Administrator |

## 💾 Database

The project uses JSON files as a simple database.

- `users.json` — stores user information.
- `products.json` — stores product information.
- `categories.json` — stores categories.
- `orders.json` — stores customer orders.
- `carts.json` — stores shopping cart information.

The JSON repository provides basic CRUD operations:

- Create
- Read
- Update
- Delete

## 🧠 OOP Concepts

The project demonstrates the following Object-Oriented Programming concepts:

- **Encapsulation:** Private password, price, and stock attributes.
- **Inheritance:** Admin and Customer inherit from User.
- **Polymorphism:** Different dashboard methods for Admin and Customer.
- **Composition:** Order and OrderItem relationships.
- **Classes and Objects:** Separate models for system entities.

## 🎨 Console Interface

The application includes a colored console interface with separate menus for administrators and customers, formatted product tables, and success and error messages.

## 👨‍💻 Author

Developed as a Python Bootcamp Final Project.

**Project:** E-Commerce Management System  
**Language:** Python  
**Application Type:** Console-Based Application
