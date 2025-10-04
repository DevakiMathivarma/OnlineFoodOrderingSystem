from django.shortcuts import render, redirect, get_object_or_404
from restaurants.models import MenuItem
from .models import CartItem, Order
from django.contrib.auth.decorators import login_required

@login_required
def add_to_cart(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    cart_item, created = CartItem.objects.get_or_create(user=request.user, item=item)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart')

@login_required
def cart(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total = sum([c.total_price for c in cart_items])
    return render(request, 'orders/cart.html', {'cart_items': cart_items, 'total': total})

@login_required
def checkout(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total = sum([c.total_price for c in cart_items])
    if request.method == 'POST':
        order = Order.objects.create(user=request.user, total_price=total)
        order.items.set(cart_items)
        order.save()
        cart_items.delete()
        return render(request, 'orders/success.html', {'order': order})
    return render(request, 'orders/checkout.html', {'cart_items': cart_items, 'total': total})
