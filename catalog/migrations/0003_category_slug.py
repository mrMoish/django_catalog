from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("catalog", "0002_product_owner_is_published_permission")]

    operations = [
        migrations.AddField(
            model_name="category",
            name="slug",
            field=models.SlugField(
                max_length=100, null=True, allow_unicode=True, verbose_name="Slug"
            ),
        ),
    ]
