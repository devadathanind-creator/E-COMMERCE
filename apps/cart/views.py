from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from apps.products.models import Product

from .models import Cart, CartItem, Coupon


def get_cart(user):
    cart, _ = Cart.objects.get_or_create(user=user)
    return cart


@login_required
def cart_detail(request):
    cart = get_cart(request.user)
    return render(request, "cart/cart.html", {"cart": cart})


@login_required
@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    cart = get_cart(request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
    item.save()
    return JsonResponse({"message": "Added to cart", "cart_count": sum(i.quantity for i in cart.items.all())})


@login_required
@require_POST
def update_quantity(request, item_id):
    item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
    quantity = max(1, int(request.POST.get("quantity", 1)))
    item.quantity = min(quantity, item.product.stock or quantity)
    item.save()
    return JsonResponse({"item_total": str(item.total), "cart_total": str(item.cart.total), "quantity": item.quantity})


@login_required
def remove_item(request, item_id):
    item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
    item.delete()
    messages.info(request, "Item removed from cart.")
    return redirect("cart:detail")


@login_required
@require_POST
def apply_coupon(request):
    cart = get_cart(request.user)
    code = request.POST.get("code", "").strip().upper()
    coupon = Coupon.objects.filter(code__iexact=code, active=True).first()
    if coupon:
        cart.coupon = coupon
        cart.save()
        messages.success(request, "Coupon applied.")
    else:
        messages.error(request, "Invalid coupon.")
    return redirect("cart:detail")
