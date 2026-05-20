from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.generic import DetailView, ListView, TemplateView

from .models import Category, Product, Wishlist


class HomeView(TemplateView):
    template_name = "products/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["featured_products"] = Product.objects.filter(is_active=True, is_featured=True)[:8]
        context["asgard_products"] = Product.objects.filter(
            is_active=True, category__slug="asgard-relics"
        ).select_related("category")[:12]
        context["latest_products"] = Product.objects.filter(is_active=True)[:8]
        context["categories"] = Category.objects.filter(is_active=True)[:6]
        return context


class ShopView(ListView):
    template_name = "products/shop.html"
    context_object_name = "products"
    paginate_by = 12

    def get_queryset(self):
        qs = Product.objects.filter(is_active=True).select_related("category")
        query = self.request.GET.get("q", "").strip()
        category = self.kwargs.get("slug") or self.request.GET.get("category")
        min_price = self.request.GET.get("min_price")
        max_price = self.request.GET.get("max_price")
        sort = self.request.GET.get("sort", "latest")
        if query:
            qs = qs.filter(Q(name__icontains=query) | Q(description__icontains=query))
        if category:
            qs = qs.filter(category__slug=category)
        if min_price:
            qs = qs.filter(price__gte=min_price)
        if max_price:
            qs = qs.filter(price__lte=max_price)
        sort_map = {
            "price_asc": "price",
            "price_desc": "-price",
            "name": "name",
            "latest": "-created_at",
        }
        return qs.order_by(sort_map.get(sort, "-created_at"))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.filter(is_active=True)
        context["active_category"] = self.kwargs.get("slug") or self.request.GET.get("category", "")
        return context


class ProductDetailView(DetailView):
    model = Product
    template_name = "products/product_detail.html"
    context_object_name = "product"

    def get_queryset(self):
        return Product.objects.filter(is_active=True).select_related("category").prefetch_related("gallery")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["related_products"] = Product.objects.filter(
            category=self.object.category, is_active=True
        ).exclude(pk=self.object.pk)[:4]
        return context


def live_search(request):
    query = request.GET.get("q", "").strip()
    products = Product.objects.filter(is_active=True, name__icontains=query)[:8] if query else []
    return JsonResponse(
        {
            "results": [
                {"name": p.name, "url": p.get_absolute_url(), "price": str(p.price)}
                for p in products
            ]
        }
    )


def toggle_wishlist(request, product_id):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required"}, status=403)
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    item, created = Wishlist.objects.get_or_create(user=request.user, product=product)
    if not created:
        item.delete()
    return JsonResponse({"wishlisted": created})


def wishlist(request):
    items = []
    if request.user.is_authenticated:
        items = Wishlist.objects.filter(user=request.user).select_related("product")
    paginator = Paginator(items, 12)
    page = paginator.get_page(request.GET.get("page"))
    return render(request, "products/wishlist.html", {"page_obj": page, "items": page.object_list})
