from .models import Cart


def cart_totals(request):
    if not request.user.is_authenticated:
        return {"cart_count": 0, "cart_total": 0}
    cart, _ = Cart.objects.get_or_create(user=request.user)
    return {"cart_count": sum(i.quantity for i in cart.items.all()), "cart_total": cart.total}
