from django.urls import path

from . import views

app_name = "products"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("shop/", views.ShopView.as_view(), name="shop"),
    path("category/<slug:slug>/", views.ShopView.as_view(), name="category"),
    path("product/<slug:slug>/", views.ProductDetailView.as_view(), name="detail"),
    path("search/live/", views.live_search, name="live_search"),
    path("wishlist/", views.wishlist, name="wishlist"),
    path("wishlist/<int:product_id>/toggle/", views.toggle_wishlist, name="toggle_wishlist"),
]
