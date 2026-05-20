from .models import Category


def shop_categories(request):
    return {"nav_categories": Category.objects.filter(is_active=True)[:8]}
