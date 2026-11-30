from django.db import migrations
from django.utils.text import slugify


def fill_slugs(apps, schema_editor):
    Category = apps.get_model("catalog", "Category")
    used = set()
    for category in Category.objects.order_by("pk"):
        base = slugify(category.name, allow_unicode=True) or "category"
        slug, n = base, 1
        while slug in used:
            n += 1
            slug = f"{base}-{n}"
        used.add(slug)
        category.slug = slug
        category.save(update_fields=["slug"])


class Migration(migrations.Migration):
    dependencies = [("catalog", "0003_category_slug")]

    operations = [migrations.RunPython(fill_slugs, migrations.RunPython.noop)]
