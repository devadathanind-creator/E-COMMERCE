from django.urls import path

from . import views

app_name = "payments"

urlpatterns = [
    path("razorpay/<str:order_number>/", views.create_razorpay_order, name="razorpay"),
    path("stripe/<str:order_number>/", views.create_stripe_session, name="stripe"),
]
