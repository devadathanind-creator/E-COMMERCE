import uuid

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from apps.accounts.models import Address
from apps.cart.models import Cart

from .models import Order, OrderItem


@login_required
def checkout(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    addresses = request.user.addresses.all()
    if request.method == "POST":
        if not cart.items.exists():
            messages.error(request, "Your cart is empty.")
            return redirect("cart:detail")
        address = get_object_or_404(Address, pk=request.POST.get("address"), user=request.user)
        order = Order.objects.create(
            user=request.user,
            address=address,
            order_number=uuid.uuid4().hex[:12].upper(),
            payment_method=request.POST.get("payment_method", "cod"),
            subtotal=cart.subtotal,
            discount=cart.discount,
            total=cart.total,
        )
        for item in cart.items.select_related("product"):
            OrderItem.objects.create(order=order, product=item.product, price=item.product.price, quantity=item.quantity)
        cart.items.all().delete()
        cart.coupon = None
        cart.save()
        messages.success(request, "Order placed successfully.")
        return redirect(reverse("orders:detail", kwargs={"order_number": order.order_number}))
    return render(request, "orders/checkout.html", {"cart": cart, "addresses": addresses})


@login_required
def order_history(request):
    return render(request, "orders/order_history.html", {"orders": request.user.orders.all()})


@login_required
def order_detail(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, "orders/order_detail.html", {"order": order})


@login_required
def invoice(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, "orders/invoice.html", {"order": order})
