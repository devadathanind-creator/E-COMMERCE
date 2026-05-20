# UrbanCart Django Ecommerce

A complete local Django ecommerce starter with reusable templates, SQLite, product catalog, cart, checkout, orders, payment integration structure, and a staff dashboard.

## Features

- User registration, login/logout, password reset, profile, password change, and address management
- Categories, product detail pages, featured products, related products, search, filtering, sorting, pagination, and wishlist
- AJAX add-to-cart, quantity updates, coupon support, checkout, order history, tracking view, and printable invoice
- Cash on delivery, Razorpay endpoint structure, and Stripe endpoint structure
- Staff dashboard for sales metrics, users, products, categories, and orders
- Responsive HTML/CSS/vanilla JavaScript frontend with sticky navbar, dark/light mode, live search, gallery preview, and toast notifications
- SQLite development database, Django templates, static/media setup, migrations, fixtures, and environment variable setup

## Project Structure

```text
ecommerce_project/
  apps/
    accounts/
    products/
    cart/
    orders/
    payments/
    dashboard/
  ecommerce_project/
  fixtures/
  static/
    css/
    js/
  templates/
    accounts/
    cart/
    dashboard/
    orders/
    partials/
    products/
  manage.py
  requirements.txt
```

## Setup

```bash
cd ecommerce_project
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py loaddata fixtures/demo_data.json
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Useful URLs

- Storefront: `http://127.0.0.1:8000/`
- Shop: `http://127.0.0.1:8000/shop/`
- Cart: `http://127.0.0.1:8000/cart/`
- Staff dashboard: `http://127.0.0.1:8000/dashboard/`
- Django admin: `http://127.0.0.1:8000/admin/`

## Payment Keys

Add test keys to `.env` when you are ready to wire real gateway calls:

```env
RAZORPAY_KEY_ID=
RAZORPAY_KEY_SECRET=
STRIPE_PUBLIC_KEY=
STRIPE_SECRET_KEY=
```

The current payment endpoints intentionally return structured JSON placeholders so secrets are not hardcoded. Replace those sections in `apps/payments/views.py` with verified Razorpay/Stripe SDK calls for production.
