# Django Shop Project

A minimal Django shop project with products, cart session functionality, and order placement.

## Features
- Product listing at `/products/`
- Add to cart with quantity stored in session
- View cart at `/products/cart/`
- Place order form at `/orders/place/`
- View orders at `/orders/`

## Setup
1. Create and activate a Python virtual environment.
2. Install dependencies:
   ```bash
   pip install django
   ```
3. Apply migrations:
   ```bash
   python manage.py migrate
   ```
4. Create a superuser (optional for admin):
   ```bash
   python manage.py createsuperuser
   ```
5. Run server:
   ```bash
   python manage.py runserver
   ```
6. Open app:
   - Products: `http://127.0.0.1:8000/products/`
   - Cart: `http://127.0.0.1:8000/products/cart/`
   - Place order: `http://127.0.0.1:8000/orders/place/`
   - Order list: `http://127.0.0.1:8000/orders/`

## Documentation
See `DOCUMENTATION.md` for architecture, models, and endpoints.

## Screenshots
Add output screenshots in `screenshots/` and update this file with markdown image links.

![Product List Screenshot](screenshots/product_list.png)

## Output Folder
Saved sample output files are in `output/`.
- `output/product_list_output.txt`: sample HTML output for `/products/` listing.

## GitHub Publish Steps
1. Create a repository on GitHub.
2. Add remote and push:
   ```bash
   git remote add origin https://github.com/<your-username>/<repo>.git
   git branch -M main
   git push -u origin main
   ```
