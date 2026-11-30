from django.conf import settings
from django.core.cache import cache

from catalog.models import Category, Product

CATEGORY_CACHE_KEY = "category_{id}"


def get_category_cache_key(category_id):
    return CATEGORY_CACHE_KEY.format(id=category_id)


def get_products_by_category(category_id):
    """Возвращает список опубликованных продуктов указанной категории.

    Данные кешируются в Redis по ключу ``category_{id}`` на CATEGORY_CACHE_TTL секунд.
    Если категории не существует, возбуждается Category.DoesNotExist.
    """
    key = get_category_cache_key(category_id)
    products = cache.get(key)
    if products is None:
        # Проверяем существование категории (и не кешируем ответ для несуществующей).
        Category.objects.only("pk").get(pk=category_id)
        products = list(
            Product.objects.filter(category_id=category_id, is_published=True)
        )
        cache.set(key, products, settings.CATEGORY_CACHE_TTL)
    return products


def invalidate_category_cache(category_id):
    """Сбрасывает кеш списка продуктов категории."""
    cache.delete(get_category_cache_key(category_id))
