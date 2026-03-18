from django.shortcuts import render
from .models import Product
from django.shortcuts import render,get_object_or_404,redirect

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})

# Add to cart
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        cart[str(product_id)] +=1
    else:
        cart[str(product_id)] =1
    request.session['cart'] = cart
    return redirect('cart_view')
# Cart page
def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total =0
    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'products/cart.html', {
        'cart_items': cart_items,
        'total': total
    })
