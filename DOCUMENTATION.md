# Documentation for Django Shop Project

## Project Structure
- `shop_project/`: Django settings and URL configuration
- `products/`: Product app with models, views, templates, cart logic
- `orders/`: Order app with order form and list
- `templates/`: app templates for product listing, cart, orders

## Models
### products/models.py
- `Product`: name, price, image fields

### orders/models.py
- `Order`: fields for customer details and order data

## Views
### products/views.py
- `product_list(request)`: Displays all products
- `add_to_cart(request, product_id)`: Adds product to session cart
- `cart_view(request)`: Shows cart items and total

### orders/views.py
- `place_order(request)`: Creates order from `OrderForm`
- `order_list(request)`: Displays all saved orders

## Endpoints
- `/products/` -> Product list
- `/products/add/<id>/` -> Add product to cart
- `/products/cart/` -> Cart page
- `/orders/place/` -> Place order
- `/orders/` -> List all orders

## How to Run
1. Setup virtualenv and install django.
2. Run `python manage.py migrate`.
3. Create superuser if needed.
4. Run `python manage.py runserver`.
5. Use the endpoints above.

## Screenshots
Place your screenshots in `screenshots/` and reference them from this file:
- `screenshots/product-list.png`
- `screenshots/cart.png`
- `screenshots/place-order.png`
