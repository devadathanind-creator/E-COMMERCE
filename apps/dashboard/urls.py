from django.urls import path

from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.dashboard, name="home"),
    path("products/", views.product_manage, name="products"),
    path("categories/", views.category_manage, name="categories"),
    path("orders/", views.order_manage, name="orders"),
    path("users/", views.user_manage, name="users"),
    path("orders/<str:order_number>/status/", views.update_order_status, name="order_status"),
]
