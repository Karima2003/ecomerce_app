🛒 E-Commerce Web Application (Built From Scratch)

A complete Full-Stack E-Commerce Web Application entirely designed and implemented from scratch, covering:

Database architecture

Backend business logic

REST API development

Frontend user interface

The core foundation of this system is a robust relational database built with Oracle Database Express Edition.

🏗️ System Architecture

The application follows a three-tier architecture:

Database Layer – Oracle XE

Backend Layer – Flask (REST API)

Frontend Layer – React

💾 Oracle Database Architecture (Designed From Scratch)

The database was manually modeled and implemented without auto-generated schemas or ORM migrations.

📊 Database Design

The system includes 10 fully normalized relational tables:

CATEGORIES

CUSTOMERS

USERS

PRODUCTS

ADDRESSES

ORDERS

ORDER_ITEMS

INVENTORY_TRANSACTIONS

REVIEWS

PAYMENTS

🔧 Advanced Oracle Features Used

Primary & Foreign Key constraints

CHECK and UNIQUE constraints

Custom SEQUENCES for ID auto-generation

BEFORE INSERT TRIGGERS for automated primary keys

Custom VIEWS for:

Product catalog summary

Customer order tracking

🔐 Data Integrity & Reliability

Referential integrity enforcement

Transaction consistency

Secure payment tracking (only transaction_id stored)

Clear separation between Customer and User entities

This Oracle-centered architecture ensures scalability, reliability, and enterprise-level database management.

⚙️ Backend Implementation

The backend was developed using:

Flask

cx_Oracle

Flask-JWT-Extended

🔧 Backend Features

JWT-based authentication

Role management (Admin / Customer)

Secure password hashing

Parameterized SQL queries (SQL injection prevention)

Product CRUD operations

Order lifecycle management

Payment status tracking

Inventory transaction logging

Review system

🎨 Frontend Implementation

The frontend was built using:

React

Axios for API communication

JWT-based authentication handling

Responsive UI design

🖥️ Frontend Features

Product catalog with search

Product detail page

Shopping cart system

Secure login & registration

Order validation and tracking

Order history

Review submission

Payment workflow

🔐 Security Implementation

JWT Authentication

Password hashing

Input validation

Parameterized SQL queries

No sensitive payment data stored


🎯 Project Highlights

✅ Fully built from scratch
✅ Manual Oracle database design
✅ Enterprise-style relational modeling
✅ Secure RESTful backend
✅ Complete end-to-end implementation

👩‍💻 Author

Karima Chakkour
Big Data & Artificial Intelligence
