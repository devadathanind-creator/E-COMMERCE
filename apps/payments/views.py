from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST

from apps.orders.models import Order

from .models import Payment


@login_required
@require_POST
def create_razorpay_order(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    Payment.objects.get_or_create(order=order, provider="razorpay", defaults={"status": "created"})
    return JsonResponse(
        {
            "key": settings.RAZORPAY_KEY_ID,
            "amount": int(order.total * 100),
            "currency": "INR",
            "order_number": order.order_number,
            "message": "Wire this endpoint to razorpay.Client in production after adding verified keys.",
        }
    )


@login_required
@require_POST
def create_stripe_session(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    Payment.objects.get_or_create(order=order, provider="stripe", defaults={"status": "created"})
    return JsonResponse(
        {
            "public_key": settings.STRIPE_PUBLIC_KEY,
            "amount": int(order.total * 100),
            "currency": "inr",
            "order_number": order.order_number,
            "message": "Stripe Checkout session creation belongs here once live/test keys are configured.",
        }
    )
