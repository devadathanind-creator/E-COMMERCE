from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render

from apps.orders.models import Order
from apps.products.models import Category, Product


@staff_member_required
def dashboard(request):
    orders = Order.objects.all()
    context = {
        "order_count": orders.count(),
        "sales_total": orders.aggregate(total=Sum("total"))["total"] or 0,
        "product_count": Product.objects.count(),
        "user_count": User.objects.count(),
        "recent_orders": orders[:8],
    }
    return render(request, "dashboard/dashboard.html", context)


@staff_member_required
def product_manage(request):
    return render(request, "dashboard/products.html", {"products": Product.objects.select_related("category")})


@staff_member_required
def category_manage(request):
    return render(request, "dashboard/categories.html", {"categories": Category.objects.all()})


@staff_member_required
def order_manage(request):
    orders = Order.objects.select_related("user").all()
    return render(request, "dashboard/orders.html", {"orders": orders})


@staff_member_required
def user_manage(request):
    return render(request, "dashboard/users.html", {"users": User.objects.all()})


@staff_member_required
def update_order_status(request, order_number):
    order = get_object_or_404(Order, order_number=order_number)
    if request.method == "POST":
        order.status = request.POST.get("status", order.status)
        order.save()
        messages.success(request, "Order status updated.")
    return redirect("dashboard:orders")
