
# E-Commerce FastAPI

## Install Requirements

pip install -r requirements.txt

## Run Project

uvicorn main:app --reload

## Swagger Docs

http://127.0.0.1:8000/docs

# FastAPI Ecommerce Backend

A scalable Ecommerce Backend built using:

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy

---

# Features

- Product CRUD
- Liked Products
- User Management
- Orders
- Basket/Cart
- Audit Logs
- Recent Searches
- Out Of Stock Notifications
- Payment Methods
- Timestamped Responses

---

# Project Structure

```text
ecommerce-fastapi/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models/
│   ├── routes/
│   ├── schemas/
│   ├── utils/
│   └── services/
│
├── requirements.txt
└── README.md
```

---

# Setup

## 1. Create Virtual Environment

```bash
python -m venv venv
```

---

## 2. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# PostgreSQL Setup

## Create Database

```sql
CREATE DATABASE ecommerce_db;
```

---

# Run Application

```bash
uvicorn app.main:app --reload
```

---

# Swagger API Docs

Open:

```text
http://127.0.0.1:8000/docs
```

---

# SQL Queries

---

# PRODUCTS TABLE

## Create Products Table

```sql
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    description TEXT,
    price NUMERIC(10,2),
    stock INTEGER,
    liked BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## Insert Single Product

```sql
INSERT INTO products
(
    name,
    description,
    price,
    stock,
    liked
)
VALUES
(
    'iPhone 15',
    'Apple Mobile',
    79999,
    10,
    true
);
```

---

## Insert Multiple Products

```sql
INSERT INTO products
(
    name,
    description,
    price,
    stock,
    liked
)
VALUES
(
    'Samsung S24',
    'Samsung Flagship',
    69999,
    5,
    true
),
(
    'OnePlus 12',
    'Gaming Mobile',
    59999,
    8,
    false
),
(
    'Realme GT',
    'Budget Gaming Phone',
    29999,
    20,
    true
);
```

---

## Get All Products

```sql
SELECT * FROM products;
```

---

## Get Product By ID

```sql
SELECT * FROM products
WHERE id = 1;
```

---

## Get Liked Products

```sql
SELECT * FROM products
WHERE liked = true;
```

---

## Get Products With Stock

```sql
SELECT * FROM products
WHERE stock > 0;
```

---

## Get Out Of Stock Products

```sql
SELECT * FROM products
WHERE stock = 0;
```

---

## Update Product

```sql
UPDATE products
SET
    price = 85000,
    stock = 7
WHERE id = 1;
```

---

## Delete Product

```sql
DELETE FROM products
WHERE id = 1;
```

---

## Search Products

```sql
SELECT * FROM products
WHERE name ILIKE '%iphone%';
```

---

## Sort Products

### Low To High

```sql
SELECT * FROM products
ORDER BY price ASC;
```

### High To Low

```sql
SELECT * FROM products
ORDER BY price DESC;
```

---

## Pagination

```sql
SELECT * FROM products
LIMIT 5 OFFSET 0;
```

---

## Count Products

```sql
SELECT COUNT(*) FROM products;
```

---

## Average Product Price

```sql
SELECT AVG(price) FROM products;
```

---

# USERS TABLE

## Create Users Table

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    email VARCHAR(255) UNIQUE,
    password VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## Insert User

```sql
INSERT INTO users
(
    name,
    email,
    password
)
VALUES
(
    'Nagaraju',
    'nagaraju@gmail.com',
    'password123'
);
```

---

## Get All Users

```sql
SELECT * FROM users;
```

---

# ORDERS TABLE

## Create Orders Table

```sql
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    total_amount NUMERIC(10,2),
    status VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## Insert Order

```sql
INSERT INTO orders
(
    user_id,
    total_amount,
    status
)
VALUES
(
    1,
    99999,
    'PLACED'
);
```

---

# JOINS

## Get Users With Orders

```sql
SELECT
    users.name,
    orders.total_amount,
    orders.status
FROM orders
JOIN users
ON users.id = orders.user_id;
```

---

# ALTER TABLE

## Add Column

```sql
ALTER TABLE products
ADD COLUMN category VARCHAR(100);
```

---

## Rename Column

```sql
ALTER TABLE products
RENAME COLUMN stock TO quantity;
```

---

## Delete Column

```sql
ALTER TABLE products
DROP COLUMN category;
```

---

# DELETE TABLE

```sql
DROP TABLE products;
```

---

# TRUNCATE TABLE

```sql
TRUNCATE TABLE products RESTART IDENTITY;
```

---

# INDEXES

## Create Index

```sql
CREATE INDEX idx_products_name
ON products(name);
```

---

# JSONB

## Create JSONB Table

```sql
CREATE TABLE product_metadata (
    id SERIAL PRIMARY KEY,
    details JSONB
);
```

---

## Insert JSONB Data

```sql
INSERT INTO product_metadata(details)
VALUES (
    '{"color":"black","ram":"8GB"}'
);
```

---

# TRANSACTIONS

```sql
BEGIN;

UPDATE products
SET stock = stock - 1
WHERE id = 1;

COMMIT;
```

---

# Important SQL Topics

- CRUD Operations
- WHERE Conditions
- ORDER BY
- LIMIT/OFFSET
- JOINS
- INDEXES
- JSONB
- TRANSACTIONS
- RELATIONSHIPS
- PERFORMANCE OPTIMIZATION

---

# Recommended Learning

- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL Indexing
- JWT Authentication
- Redis
- Docker
- AWS Deployment

---

# Future Improvements

- JWT Login
- Role Based Access
- Redis Caching
- ElasticSearch
- Kafka Events
- Payment Gateway
- Notification Service
- Microservices
- Kubernetes
