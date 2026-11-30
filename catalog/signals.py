from django.db.models.signals import post_delete, post_save, pre_save
from django.dispatch import receiver

from catalog.models import Product
from catalog.services import invalidate_category_cache


@receiver(pre_save, sender=Product)
def reset_old_category_cache(sender, instance, **kwargs):
    """Если продукт переносят в другую категорию, сбрасываем кеш старой."""
    if instance.pk:
        old = (
            Product.objects.filter(pk=instance.pk)
            .values_list("category_id", flat=True)
            .first()
        )
        if old is not None and old != instance.category_id:
            invalidate_category_cache(old)


@receiver([post_save, post_delete], sender=Product)
def reset_category_cache(sender, instance, **kwargs):
    """Любое изменение продукта сбрасывает кеш его категории."""
    invalidate_category_cache(instance.category_id)
