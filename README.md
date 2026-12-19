# Django E-commerce Project

## About
A web-based e-commerce application developed using Python and Django. It allows users to browse products, manage their shopping cart, maintain delivery addresses, and place orders.

## Technologies Used
- Python
- Django
- Django REST Framework
- HTML
- CSS
- JavaScript
- Django ORM

## Features
- User Registration and Login
- User Profile Management
- Product Listing
- Shopping Cart Management
- Add, Update and Delete Cart Items
- Address Management
- Order Placement
- Order Details and Order History
- REST API using Django REST Framework

## Project Structure
- `authen/` – User authentication and profile management
- `base/` – Home page and base functionality
- `product/` – Product management
- `cart/` – Shopping cart functionality
- `orders/` – Address and order management
- `myproject/` – Django project configuration
- `static/` – CSS files
- `templates/` – HTML templates

## How to Run the Project

1. Clone the repository:
   ```bash
   git clone https://github.com/swethaperumal2303-create/Django-Ecommerce-Project.git
   ```

2. Navigate to the project folder:
   ```bash
   cd Django-Ecommerce-Project
   ```

3. Install Django and Django REST Framework:
   ```bash
   pip install django djangorestframework
   ```

4. Apply migrations:
   ```bash
   python manage.py migrate
   ```

5. Run the development server:
   ```bash
   python manage.py runserver
   ```

6. Open `http://127.0.0.1:8000/` in your browser.
